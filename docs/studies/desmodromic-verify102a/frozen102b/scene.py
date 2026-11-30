from audit import *
import struct
def export():
    raw=bytearray();vw=[];ac=[];nodes=[];meshes=[];mats=[]
    colors={'steel':[.53,.58,.62],'bronze':[.84,.53,.19],'al':[.68,.73,.77],'pa':[.18,.30,.44],'motor':[.38,.41,.47],'cell':[.32,.45,.58],'wire':[.76,.19,.15],'fr4':[.12,.45,.28],'ic':[.12,.12,.14]}
    for k,c in colors.items():mats.append(dict(name=k,pbrMetallicRoughness=dict(baseColorFactor=c+[1],metallicFactor=.63 if k in ('steel','bronze','al') else .05,roughnessFactor=.42)))
    def data(a,ty,cc,target,bound):
        b=a.tobytes();offset=len(raw);raw.extend(b);raw.extend(b'\x00'*(-len(b)%4))
        vw.append(dict(buffer=0,byteOffset=offset,byteLength=len(b),target=target))
        d=dict(bufferView=len(vw)-1,componentType=cc,count=len(a),type=ty)
        if bound:d.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
        ac.append(d);return len(ac)-1
    for n,(q,m,k) in v.items():
        s=q.to_mesh();vert=np.ascontiguousarray(s.vert_properties[:,:3],dtype='<f4')*.001
        points=data(vert,'VEC3',5126,34962,True);idx=data(np.array(s.tri_verts,dtype='<u4').ravel(),'SCALAR',5125,34963,False)
        nodes.append(dict(name=n,mesh=len(meshes),extras=dict(group=k)))
        meshes.append(dict(name=n,primitives=[dict(attributes=dict(POSITION=points),indices=idx,material=list(colors).index(m))]))
    d=dict(asset=dict(version='2.0',generator='Take 102b; meters in GLB, Z-up engineering axes; PARK'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,materials=mats,buffers=[dict(byteLength=len(raw))],bufferViews=vw,accessors=ac)
    j=json.dumps(d,sort_keys=True,separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    (O/'park102b.glb').write_bytes(b'glTF'+struct.pack('<II',2,28+len(j)+len(raw))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(raw),b'BIN\x00')+raw)
if __name__=='__main__':export()
