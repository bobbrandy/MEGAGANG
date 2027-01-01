from square_kit import face

def brickwork(l,z,rows,tone):
    # Only the outward mortar surface is visible. Keep vertical joints
    # inside each course so there are no coplanar overlaps.
    def strip(x,u,lo,hi):
        face([(x,.014,lo),(x,.014,hi),(u,.014,hi),(u,.014,lo)],tone)
    for j in range(rows):
        bottom=z+j*.144
        strip(0,l,bottom-.0065,bottom+.0065)
        for k in range(int(l/.49)):
            x=.1+.49*k+.24*(j%2)
            strip(x-.008,x+.008,bottom+.007,bottom+.137)
