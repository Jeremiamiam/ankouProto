import bpy, sys, os
from mathutils import Vector as V, Matrix
SRC, OUT = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=SRC)
S = 2.0/7.75; Z0 = -6.96
def T(x,y,z): return V((x, y, z - Z0)) * S
dg = bpy.context.evaluated_depsgraph_get()

# ---- 1. pieces -> one mesh with rigid vertex groups
parts = [('Bassin.001','C','pelvis'),('Cylinder','C','spine_01'),('Corps.RTK.Yoy','C','spine_02'),('Head.2','C','head'),('Cylinder.003','C','weapon_r')]
for sd in 'lr':
    s = sd.upper()
    parts += [('Jambe.003',s,'upperarm_'+sd),('Jambe.001',s,'upperarm_'+sd),('Jambe.004',s,'lowerarm_'+sd),('Cube',s,'hand_'+sd),
              ('Jambe.002',s,'thigh_'+sd),('Jambe',s,'calf_'+sd),('Pied',s,'foot_'+sd)]
verts, faces, vg = [], [], {}
for on, side, bone in parts:
    o = bpy.data.objects[on]; oe = o.evaluated_get(dg); m = oe.to_mesh(); mw = oe.matrix_world
    ws = [mw @ v.co for v in m.vertices]; mp = {}
    for p in m.polygons:
        c = sum((ws[i] for i in p.vertices), V()) / len(p.vertices)
        if (side == 'L' and c.x <= 0) or (side == 'R' and c.x >= 0): continue
        f = []
        for i in p.vertices:
            if i not in mp:
                mp[i] = len(verts); verts.append(T(*ws[i])); vg.setdefault(bone, []).append(mp[i])
            f.append(mp[i])
        faces.append(f)
    oe.to_mesh_clear()
me = bpy.data.meshes.new('SK_Ankou'); me.from_pydata(verts, [], faces); me.update()
for p in me.polygons: p.use_smooth = True
mesh = bpy.data.objects.new('SK_Ankou', me)
g = bpy.data.materials.get('Granit')
if g: me.materials.append(g)

# ---- 2. armature (UE names)
B = {  # name: (head, tail, parent, deform)
 'root':     (T(0,0,-6.96), T(0,-1.2,-6.96), None, True),
 'pelvis':   (T(0,0,-3.8),  T(0,0,-3.6),  'root', True),
 'spine_01': (T(0,0,-3.6),  T(0,0,-2.2),  'pelvis', True),
 'spine_02': (T(0,0,-2.2),  T(0,0,-0.85), 'spine_01', True),
 'head':     (T(0,0,-0.85), T(0,0,0.79),  'spine_02', True),
}
for sd, sg in (('l',1),('r',-1)):
    B.update({
     'upperarm_'+sd: (T(1.2*sg,0,-1.2), T(1.85*sg,0.05,-2.5), 'spine_02', True),
     'lowerarm_'+sd: (T(1.85*sg,0.05,-2.5), T(2.5*sg,0,-3.85), 'upperarm_'+sd, True),
     'hand_'+sd:     (T(2.5*sg,0,-3.85), T(2.65*sg,0,-4.5), 'lowerarm_'+sd, True),
     'thigh_'+sd:    (T(0.45*sg,0,-4.15), T(0.5*sg,-0.05,-5.4), 'pelvis', True),
     'calf_'+sd:     (T(0.5*sg,-0.05,-5.4), T(0.55*sg,0,-6.6), 'thigh_'+sd, True),
     'foot_'+sd:     (T(0.55*sg,0,-6.6), T(0.55*sg,-0.6,-6.85), 'calf_'+sd, True),
     # controls
     'IK_foot_'+sd:  (T(0.55*sg,0,-6.6), T(0.55*sg,-0.6,-6.6), 'root', False),
     'POLE_knee_'+sd:(T(0.5*sg,-3,-5.4), T(0.5*sg,-3.4,-5.4), 'root', False),
     'IK_hand_'+sd:  (T(2.5*sg,0,-3.85), T(2.65*sg,0,-4.5), 'root', False),
     'POLE_elbow_'+sd:(T(1.85*sg,3,-2.5), T(1.85*sg,3.4,-2.5), 'root', False),
    })
B['weapon_r'] = (T(-2.585,0,-4.36), T(-2.585,-1.2,-4.36), 'hand_r', True)
B['CTRL_head'] = (T(0,0,-0.85), T(0,0,0.3), 'root', False)

arm = bpy.data.armatures.new('Armature'); rig = bpy.data.objects.new('Armature', arm)
col = bpy.data.collections.new('ANKOU_RIG'); bpy.context.scene.collection.children.link(col)
col.objects.link(rig); col.objects.link(mesh)
for c in bpy.data.collections:
    if c != col and c.name in bpy.context.view_layer.layer_collection.children:
        bpy.context.view_layer.layer_collection.children[c.name].exclude = True
for o in bpy.context.scene.collection.objects: o.hide_set(True) if o.type=='MESH' else None
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
for n, (h, t, p, d) in B.items():
    e = arm.edit_bones.new(n); e.head, e.tail, e.use_deform = h, t, d
for n, (h, t, p, d) in B.items():
    if p: arm.edit_bones[n].parent = arm.edit_bones[p]
for sd in 'lr':
    for a, b in (('lowerarm_','upperarm_'),('calf_','thigh_'),('hand_','lowerarm_'),('foot_','calf_')):
        arm.edit_bones[a+sd].use_connect = (arm.edit_bones[a+sd].head - arm.edit_bones[b+sd].tail).length < 1e-4
bpy.ops.object.mode_set(mode='POSE')

# ---- 3. constraints: IK bras/jambes, tête détachable
pb = rig.pose.bones
def ik(bone, tgt, pole, angle):
    c = pb[bone].constraints.new('IK'); c.target = rig; c.subtarget = tgt
    c.pole_target = rig; c.pole_subtarget = pole; c.pole_angle = angle; c.chain_count = 2
def rot(bone, tgt):
    c = pb[bone].constraints.new('COPY_ROTATION'); c.target = rig; c.subtarget = tgt
for sd in 'lr':
    ik('calf_'+sd, 'IK_foot_'+sd, 'POLE_knee_'+sd, -1.5708); rot('foot_'+sd, 'IK_foot_'+sd)
    ik('lowerarm_'+sd, 'IK_hand_'+sd, 'POLE_elbow_'+sd, -1.5708); rot('hand_'+sd, 'IK_hand_'+sd)
# CTRL_head : Child Of spine_02 (1) / hand_l (0) / hand_r (0) ; head copie CTRL_head
for tgt, inf in (('spine_02',1.0),('hand_l',0.0),('hand_r',0.0)):
    c = pb['CTRL_head'].constraints.new('CHILD_OF'); c.name = 'tenu_' + tgt
    c.target = rig; c.subtarget = tgt; c.influence = inf
    c.inverse_matrix = (rig.matrix_world @ arm.bones[tgt].matrix_local).inverted()
ct = pb['head'].constraints.new('COPY_TRANSFORMS'); ct.target = rig; ct.subtarget = 'CTRL_head'
# custom props pour piloter la tête depuis le panneau
for b in pb:
    if not arm.bones[b.name].use_deform: b.color.palette = 'THEME09'
bpy.ops.object.mode_set(mode='OBJECT')

# ---- 4. skin rigide
for bone, ids in vg.items():
    grp = mesh.vertex_groups.new(name=bone); grp.add(ids, 1.0, 'REPLACE')
mesh.parent = rig
md = mesh.modifiers.new('Armature', 'ARMATURE'); md.object = rig
arm.display_type = 'STICK'; rig.show_in_front = True

# check bad vertex counts
unweighted = sum(1 for v in me.vertices if not v.groups)
bpy.ops.wm.save_as_mainfile(filepath=OUT + '/ankouRig_v1.blend')
bpy.ops.object.select_all(action='DESELECT'); rig.select_set(True); mesh.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT + '/ankou_rig.glb', use_selection=True, export_format='GLB',
    export_materials='NONE', export_def_bones=True, export_animations=False, export_yup=True)
print('RESULT', len(me.vertices), len(me.polygons), 'unweighted', unweighted, 'bones', len(arm.bones),
      round(os.path.getsize(OUT + '/ankou_rig.glb')/1e6, 2), 'MB')
