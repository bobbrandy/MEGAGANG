from mesh_kit import bar,rod
white,metal,glass='e4e0d6','463f38','52606b'
def pane(t,y,w,c,H=1.61,n=2):
    bar(t,.056,y,w+.19,.14,H+.2,'88654f')
    bar(t,.136,y,w,.064,H,c)
    for j in range(n):
        a=t+w*((j+.5)/n-.5)
        bar(a,.181,y,w/n-.07,.043,H-.14,glass if j else '43535c')
    bar(t,.21,y+H*.23,w,.06,.062,c)
    bar(t,.176,y-H/2-.055,w+.24,.32,.11,'b7aa94')

def balcony(t,z,w,c,trim,closed=True,lattice=False,*,cap,nine,solid=False):
    bar(t,.6,z-.09,w+.17,1.31,.19,'928a80')
    bar(t,.15,z+1.14,w-.53,.28,2.29,c)
    for s in (-1,1):
        bar(t+s*w*.196,.312,z+1.39,w*.34,.066,1.56,glass)
        bar(t+s*w/2,.67,z+.51,.06,1.15,1.02,trim)
        if closed:
            bar(t+s*w/2,.69,z+1.87,.054,1.11,1.61,glass)
            for d in (.16,.73,1.24):bar(t+s*w/2,d,z+1.89,.058,.068,1.76,trim)
        if lattice:
            for j in range(5):
                a=z+1.03+j*.31
                for d in (.19,.69):
                    for k in (-1,1):rod((t+s*w/2,d,a+.155*(1-k)),(t+s*w/2,d+.5,a+.155*(1+k)),.019,metal,n=4)
    if (closed or solid) and not lattice:bar(t,1.18,z+.5,w,.09,1,c)
    for y in (.075,.98):bar(t,1.26,z+y,w+.07,.084,.064,trim)
    n=round(w/.28)
    for j in range(n+1):
        x=t+w*(j/n-.5)
        bar(x,1.261,z+.52,.034,.052,.89,trim)
        if not nine and j<n:
            for s in (-1,1):
                rod((x+w/n*.5,1.271,z+.55),(x+w/n*(.5+s*.42),1.271,z+.78),.018,trim,n=4)
    if closed:
        bar(t,1.184,z+1.88,w,.072,1.75,glass)
        for j in range(5):bar(t+w*(j/4-.5),1.25,z+1.88,.059,.074,1.75,trim)
        bar(t,1.25,z+2.42,w,.055,.058,trim)
        bar(t,.69,z+2.81,w+.28,1.54,.12,cap)
