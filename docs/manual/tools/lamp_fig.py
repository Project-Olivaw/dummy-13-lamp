"""Puts the parts of the owner's plate files together as the figure, by the centres of their balls and sockets.

Part names: F00..F26 are the pieces of the frame plate, A00..A24 of the armour plate (numbered by
lamp_parts.py), BP the stock backpack's place (the joint box uses it), HN the head's neck socket,
HD the lamp housing, HR the ring, GL and GR our own gripping hands (hardware/hands). mm. X = the figure's left, -Y = front, Z = up, hips at the origin.
The offsets below were read from sections of the parts; the attitudes are ours.
"""
import numpy as np
X,Y,Z=np.eye(3)
def M(R=np.eye(3),t=(0,0,0)): m=np.eye(4); m[:3,:3]=R; m[:3,3]=t; return m
def cols(x,y,z): return np.stack([x,y,z],1)
def place(R,local,at): R=np.asarray(R,float); return M(R,np.asarray(at,float)-R@np.asarray(local,float))
def rot(axis,deg):
    a=np.asarray(axis,float); a/=np.linalg.norm(a); t=np.radians(deg); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]])
    return np.eye(3)+np.sin(t)*K+(1-np.cos(t))*K@K
def about(p,R): p=np.asarray(p,float); return M(R,p-R@p)
def euler(rx=0,ry=0,rz=0): return rot(Z,rz)@rot(Y,ry)@rot(X,rx)     # rx>0 pitches the front (-Y) down
UPSIDE=cols(-Z,-X,Y)      # x down, y to -X, z back: chest, abdomen
O=np.zeros(3)
def leg(side,hip,knee,ankle,swivel=0,foot=(0,0,0)):
    """rest: straight leg under a hip ball at the origin. hip = 3x3, knee = degrees, ankle = 3x3"""
    s='L' if side>0 else 'R'; i=0 if side>0 else 1; P={}
    P[f'F{(18,15)[i]}']=place(cols(Y,Z,X),(0,9.6,-.6),O)
    out=X*side
    P['A'+('03','08')[i]]=place(cols(-out,np.cross(Z,-out),Z),(1.3,0,-1.5),O)
    T={}
    k1=np.array([0,0,-67.5]); T['F'+('19','23')[i]]=place(cols(-Y,-Z,X),(0,24.4,0),k1)
    T['A'+('18','19')[i]]=place(cols(X,-Y,-Z),(0,.1,25.),k1)
    S={}; k2=k1-Z*15
    S['F'+('14','17')[i]]=place(cols(Y,Z,X),(0,35.6,-.6),k2); S['A'+('12','15')[i]]=place(cols(X,-Z,Y),(0,-27.2,-3.),k2)
    ab=k2-Z*70; Ft={}; fo=np.array([5.,0,9.3])
    Ft['A'+('05','06')[i]]=place(cols(Y,-X,Z),fo,ab); Ft['F'+('00','01')[i]]=place(cols(-X,Z,Y),(0,5.,0),ab)
    Ft['A'+('00','01')[i]]=place(cols(Y,-X,Z),fo+np.array([23.5,0,5.6]),ab)
    K={}; K['F'+('06','16')[i]]=place(cols(Y,Z,X),(.75,-7.5,0),k2); K['A'+('07','09')[i]]=place(cols(X,Z,-Y),(0,0,0),k2+Z*7.5-Y*9.75)
    # the double clamp takes half of the knee's bend; +rx swings a hanging limb backwards
    H=about(k1,rot(X,knee/2)); k2w=(H@np.append(k2,1))[:3]
    Sh=about(k2w,rot(X,knee/2))@H
    G=M(hip); out={}
    thighspin=M(rot(Z,swivel))
    for n,m in P.items(): out[n]=G@m
    G2=G@thighspin
    for n,m in T.items(): out[n]=G2@m
    for n,m in K.items(): out[n]=G2@H@m
    for n,m in S.items(): out[n]=G2@Sh@m
    abw=(G2@Sh@np.append(ab,1))[:3]
    for n,m in Ft.items(): out[n]=M(np.asarray(ankle),abw-np.asarray(ankle)@ab)@m      # foot keeps a world attitude
    return out,abw
def arm(side,sh,up,elbow,swivel=0,wrist=np.eye(3),hand=True):
    """rest: arm hanging under the shoulder ball at the origin; sh turns the short link, up the arm (both world 3x3)"""
    i=0 if side>0 else 1; out={}; o=X*side
    link=np.asarray(sh); out['F'+('04','25')[i]]=M(link)@place(cols(np.cross(o,Z),o,Z),(0,-9.75,-.7),O)
    e=link@(o*17.5); U={}
    U['F'+('02','10')[i]]=place(cols(Y,Z,X),(0,9.6,-.6),O)
    U['A'+('16','17')[i]]=place(cols(np.cross(o,Z),o,Z),(0,-1.5,2.),O)
    k1=np.array([0,0,-47.5]); T={}
    T['F'+('09','13')[i]]=place(cols(Y,Z,X),(0,-14.2,0),k1); T['A'+('10','11')[i]]=place(cols(-Z,X,-Y),(20.4,0,0),k1)
    k2=k1-Z*15; S={}
    S['F'+('03','05')[i]]=place(cols(Y,Z,X),(-.4,19.6,-.6),k2); S['A'+('23','24')[i]]=place(cols(X,-Z,Y),(0,-1.,-2.3),k2)
    K={'F'+('21','24')[i]:place(cols(-Y,Z,-X),(.75,-7.5,0),k2)}
    w=k2-Z*37.7; Hd={'F11':place(cols(X,-Z,Y),(-1.5,-16,-3.75),w)} if hand else {}
    H=about(k1,rot(X,-elbow/2)); k2w=(H@np.append(k2,1))[:3]; Sh=about(k2w,rot(X,-elbow/2))@H
    G=M(np.asarray(up),e); G2=G@M(rot(Z,swivel))
    out['wrist']=G2@Sh@about(w,np.asarray(wrist))@M(np.eye(3),w); out['fore']=G2@Sh
    for d,g in ((U,G),(T,G2),(K,G2@H),(S,G2@Sh)):
        for n,m in d.items(): out[n]=g@m
    for n,m in Hd.items(): out[n]=G2@Sh@about(w,np.asarray(wrist))@m
    return out
def figure(p):
    """p: dict of joint attitudes. returns name -> 4x4 (figure frame, hips at the origin) and named points"""
    out={}; pts={}
    out['F26']=place(cols(-Y,X,Z),(0,0,-.6),O)
    out['A20']=place(cols(-X,Y,-Z),(0,-7,1.3),O); out['A13']=place(cols(Y,Z,X),(1,1,0),O); out['F08']=place(cols(-Z,Y,X),(14.75,0,-.6),O)
    b1=Z*27.5; RA=p.get('abdomen',np.eye(3)); A={'F12':place(UPSIDE,(17.25,0,0),O),'A14':place(cols(Y,-X,Z),(0,0,-17.4),O)}
    for n,m in A.items(): out[n]=M(RA,b1)@m
    b2=b1+RA@(Z*32.5); RC=p.get('chest',np.eye(3)); C={'F20':place(UPSIDE,(25,0,-.6),O),'A22':place(cols(-X,Y,-Z),(0,0,25),O),'A04':place(cols(X,-Y,-Z),(0,0,12.5),O)}
    GC=M(RC,b2)
    for n,m in C.items(): out[n]=GC@m
    out['BP']=GC@place(cols(-Y,X,Z),(0,0,-21.4),(0,17.5,16)); pts['peg']=(GC@np.array([0,17.5,16,1]))[:3]
    b3=b2+RC@(Z*50); RN=p.get('neck',np.eye(3)); out['F22']=M(RN,b3)@place(cols(X,Z,-Y),(0,-12.5,-.6),O); out['A02']=M(RN,b3)@place(cols(Y,-X,Z),(-2.5,0,-1),(0,0,12.5))
    b4=b3+RN@(Z*25); RH=p.get('head',np.eye(3))
    out['HN']=M(RH,b4)@place(cols(Z,X,Y),(-8.2,0,0),O)
    # housing: its slot sits on the socket's stem
    Hm=place(cols(Z,X,Y),(-26.3,0,-.3),(0,0,11.6)); out['HD']=M(RH,b4)@Hm; out['HR']=out['HD']@M(np.eye(3),(0,0,-30.3))
    pts['neck']=b4; pts['bp2w']=GC
    for s,k in ((1,'L'),(-1,'R')):
        sc=b2+RC@(Z*35+X*15*s); a=arm(s,p[f'sh{k}'],p[f'up{k}'],p[f'el{k}'],p.get(f'sw{k}',0),p.get(f'wr{k}',np.eye(3)),hand=k=='R' and p.get('hand','R')=='R')
        pts['wrist'+k]=M(np.eye(3),sc)@a.pop('wrist'); pts['fore'+k]=(M(np.eye(3),sc)@a.pop('fore'))[:3,:3]
        if k=='L' or p.get('hand')=='both': out['G'+k]=pts['wrist'+k]      # our own gripping hand: the frame plate holds one hand only
        for n,m in a.items(): out[n]=M(np.eye(3),sc)@m
        l,ab=leg(s,p[f'hip{k}'],p[f'kn{k}'],p.get(f'an{k}',np.eye(3)),p.get(f'ls{k}',0)); 
        for n,m in l.items(): out[n]=M(np.eye(3),X*20*s)@m
        pts['ankle'+k]=ab+X*20*s
    return out,pts
I=np.eye(3)
REST=dict(shL=I,shR=I,upL=I,upR=I,elL=0,elR=0,hipL=I,hipR=I,knL=0,knR=0)

# The lamp's pose, chosen by us: knees bent, chest forward, light down on the desk.
LAMP=dict(abdomen=euler(rx=6),chest=euler(rx=16),neck=euler(rx=14),head=euler(rx=36),
 hipL=euler(rx=-40,ry=-9),knL=62,lsL=6,anL=euler(rz=12),hipR=euler(rx=-30,ry=9),knR=66,lsR=-6,anR=euler(rz=-12),
 shL=euler(ry=8),upL=euler(rx=30,ry=-20),elL=60,swL=35,shR=euler(ry=-8),upR=euler(rx=-20,ry=14),elR=52,swR=8,hand='R')
