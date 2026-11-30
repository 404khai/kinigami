from solids import *
def add(v):
    def get(n):return v[n][0]
    def put(n,q):v[n]=(q,*v[n][1:])
    # One connected fork casting outside yaw motor and both reduction planes.
    q=union([get('pivot fork and idler bridge'),B(15.0,16.1,-13.35,-12.65,-7.73,15.33),B(13.8,15.95,-13.35,-12.65,14.86,15.32)])
    put('pivot fork and idler bridge',q)
    keel=union([B(-1.56,2.2,13.5,14.34,-1.0,1.0),B(1.25,2.25,-14.9,14.34,-1.0,1.0),B(1.25,2.25,-15.20,-14.40,-8.35,1.00),B(1.25,16.05,-15.20,-13.60,-8.45,-7.81),B(15.0,16.05,-14.3,-12.7,-8.45,-7.25)])
    v['machined chassis tie']=(diff(keel,get('front metal frame'),q),'al','fixed')
    # Two structural screws through lands on the tie into the fixed receiver and fork,
    # separately bored, explicit shanks/head/socket stock, no thread-load credit.
    for i,(x,y,z,part) in enumerate([(-1.25,13.97,-1.0,'front metal frame'),(15.5,-13.05,-7.81,'pivot fork and idler bridge')]):
        sleeve=cylinder('z',z-1.5,z,1.13,x,y)
        tie=get('machined chassis tie')+sleeve
        tie=diff(tie,get(part),cylinder('z',z-2,z+1.1,.46,x,y))
        put('machined chassis tie',tie)
        put(part,diff(get(part),cylinder('z',z-1.7,z+1.08,.43,x,y)))
        head=cylinder('z',z-2.1,z-1.50,.75,x,y)-cylinder('z',z-2.2,z-1.76,.35,x,y,6)
        v['frame screw '+str(i)]=(head+cylinder('z',z-1.50,z+1.02,.41,x,y),'steel','fixed')
    # Separable thrust rings, explicit faces outside each radial bearing station.
    # Axial fits are geometrical; no assumed press-fit torque or thrust rating.
    for i,(lo,hi) in enumerate([(-7.49,-7.18),(4.92,5.30)]):
        v['worm thrust collar '+str(i)]=(tube('y',lo,hi,.72,1.32,WX,WZ),'steel','worm')
    front=tube('x',-12.60,-12.56,12.50,13.52)
    rear=tube('x',-.79,-.55,8.56,10.92)
    rear+=B(-1.36,-.55,10.35,10.80,-.80,.80)
    put('front metal frame',get('front metal frame')+front+rear)
    from package import AX,ID
    v['yaw thrust collar']=(tube('z',-8.19,-7.85,1.55,2.82,AX,0),'steel','yaw')
    v['idler thrust collar']=(tube('z',10.70,11.25,.84,1.36,*ID),'steel','idler')
    return v
