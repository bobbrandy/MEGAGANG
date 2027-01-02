"""Run after build-web.py with Chrome and Playwright. Only modifies a temporary database."""
import json
import os
from pathlib import Path
import secrets
import socket
import subprocess
import tempfile
import time
from urllib.request import Request, urlopen
from urllib.error import HTTPError

from playwright.sync_api import sync_playwright

week=7*86400000
name='DistrictTest'
password=secrets.token_hex(16)
with socket.socket() as sock:
    sock.bind(('127.0.0.1',0))
    port=sock.getsockname()[1]
url=f'http://127.0.0.1:{port}'

def post(path,expected=200,**body):
    request=Request(url+'/api/'+path,data=json.dumps(body).encode(),
                    headers={'Content-Type':'application/json','Origin':url})
    try:
        with urlopen(request) as response:
            assert response.status==expected
            return json.load(response)
    except HTTPError as error:
        assert error.code==expected,(error.code,expected)
        return json.load(error)

with tempfile.TemporaryDirectory() as directory:
    clock=Path(directory)/'clock.cjs'
    stamp=Path(directory)/'now'
    start=int(time.time()*1000)
    stamp.write_text(str(start))
    clock.write_text("Date.now=()=>Number(require('fs').readFileSync(__dirname+'/now','utf8'))")
    env=dict(os.environ,PORT=str(port),MEGAGANG_DATA=directory,PUBLIC_ORIGIN='',
             MEGAGANG_ADMIN='',MEGAGANG_SOCKET='0')
    server=subprocess.Popen(['node','-r',str(clock),'tools/accounts.cjs'],env=env)
    try:
        for _ in range(100):
            assert server.poll() is None
            if (Path(directory)/'players.sqlite').exists():break
            time.sleep(.05)
        time.sleep(.2)
        profile=post('register',name=name,password=password,home='center',progress={'silver':123})
        auth=dict(name=name,session=profile['session'],version=0)
        assert profile['homeAvailable']==start+week
        stamp.write_text(str(start+week-1))
        post('save',423,**auth,changeHome='dns')
        post('save',400,**auth,progress={'home':'dns','homeChosen':0})
        post('save',400,**auth,changeHome='invalid')
        stamp.write_text(str(start+week))
        post('save',400,**auth,changeHome='center')
        with sync_playwright() as pw:
            browser=pw.chromium.launch(channel='chrome')
            page=browser.new_page()
            page.on('dialog',lambda dialog:dialog.accept())
            page.goto(url,wait_until='commit')
            page.click('#enterAccount',timeout=90000)
            page.fill('[name=nick]',name)
            page.fill('[name=password]',password)
            page.click('[value=login]')
            page.click('#accountOpen')
            page.select_option('[name=newHome]','dns')
            page.get_by_role('button',name='Змінити район').click()
            page.wait_for_function("career.data.home==='dns' && !document.querySelector('#signOut').disabled")
            assert page.locator('[name=newHome]').is_disabled()
            assert 'Наступна зміна' in page.inner_text('#account')
            assert page.evaluate('career.data.silver===123')
            page.click('#account .heading button')
            page.evaluate("scene.requestPointerLock=()=>{};document.querySelector('#start').click()")
            page.wait_for_function("document.querySelector('#online').textContent.includes('1')")
            browser.close()
        post('save',409,**auth,changeHome='center')
        fresh=post('login',name=name,password=password)
        assert fresh['progress']['home']=='dns' and fresh['homeAvailable']==start+2*week
        auth['version']=fresh['version']
        post('save',423,**auth,changeHome='center')
        print('Seven-day boundary, server enforcement, Chrome change, next run and renewed lock passed')
    finally:
        server.terminate()
        server.wait()
