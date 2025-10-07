import logging

import bpy
import bmesh
from bpy.types import Operator, Context
from mathutils import Vector

from ..model.types import SlvsSketch
from ..declarations import Operators
from .utilities import ignore_hover
from ..stateful_operator.utilities.geometry import get_evaluated_obj


logger = logging.getLogger(__name__)


def world_point_to_workplane_2d(world_point: Vector, workplane) -> Vector:
    """Convert a 3D world point to 2D workplane coordinates"""
    if not workplane or not hasattr(workplane, 'matrix_basis'):
        raise Exception("Invalid workplane")
    
    local_point = workplane.matrix_basis.inverted() @ world_point
    return Vector((local_point.x, local_point.y))


class View3D_OT_slvs_trace_vertex_simple(Operator):
    """Trace vertex from selected mesh to active sketch plane"""

    bl_idname = "view3d.slvs_trace_vertex_simple"
    bl_label = "Trace Selected Vertices"
    bl_options = {"UNDO"}

    @classmethod
    def poll(cls, context):
        # Check if there's an active sketch and any mesh object in the scene
        has_mesh = any(obj.type == 'MESH' for obj in context.scene.objects)
        return (context.scene.sketcher.active_sketch is not None and has_mesh)

    def execute(self, context: Context):
        sse = context.scene.sketcher.entities
        sketch = context.scene.sketcher.active_sketch
        
        if not sketch:
            self.report({'ERROR'}, "No active sketch found")
            return {'CANCELLED'}
        
        # Find any mesh object in edit mode with selected vertices
        target_obj = None
        selected_verts = []
        
        # Debug: Log all objects and their modes
        logger.debug("Checking objects for Edit mode meshes:")
        for obj in context.scene.objects:
            logger.debug(f"  Object: {obj.name}, Type: {obj.type}, Mode: {obj.mode}")
            if obj.type == 'MESH' and obj.mode == 'EDIT':
                # Get the mesh data - need to ensure we're getting the evaluated mesh
                bpy.context.view_layer.update()
                
                # Use bmesh to get edit mode selection data
                bm = bmesh.from_edit_mesh(obj.data)
                
                # Get selected vertices from bmesh
                selected_bmesh_verts = [v for v in bm.verts if v.select]
                logger.debug(f"  Found {len(selected_bmesh_verts)} selected vertices in {obj.name}")
                
                if selected_bmesh_verts:
                    target_obj = obj
                    # Convert bmesh vertices to regular vertices for coordinate access
                    selected_verts = selected_bmesh_verts
                    break
        
        if not target_obj:
            # More detailed error message
            edit_meshes = [obj.name for obj in context.scene.objects if obj.type == 'MESH' and obj.mode == 'EDIT']
            if edit_meshes:
                self.report({'ERROR'}, f"Found mesh(es) in Edit mode ({', '.join(edit_meshes)}) but no vertices selected")
            else:
                self.report({'ERROR'}, "No mesh objects in Edit mode found. Please enter Edit mode and select vertices")
            return {'CANCELLED'}
            
        if not selected_verts:
            self.report({'ERROR'}, "No vertices selected. Please select vertices in Edit mode")
            return {'CANCELLED'}
        
        traced_count = 0
        for vertex in selected_verts:
            try:
                # Transform vertex to world coordinates (bmesh vertex)
                world_pos = target_obj.matrix_world @ vertex.co
                
                # Transform to sketch plane coordinates
                sketch_pos = world_point_to_workplane_2d(world_pos, sketch.wp)
                
                # Create 2D point in sketch
                point_2d = sse.add_point_2d(sketch_pos, sketch)
                
                # Mark as traced and store source info
                point_2d.traced = True
                point_2d.trace_source_object = target_obj.name
                point_2d.trace_source_element = vertex.index
                
                ignore_hover(point_2d)
                traced_count += 1
                
            except Exception as e:
                logger.error(f"Failed to trace vertex {getattr(vertex, 'index', 'unknown')}: {e}")
                continue
        
        if traced_count > 0:
            self.report({'INFO'}, f"Traced {traced_count} vertices to sketch")
            context.area.tag_redraw()
            return {'FINISHED'}
        else:
            self.report({'ERROR'}, "Failed to trace any vertices")
            return {'CANCELLED'}


class View3D_OT_slvs_trace_edge_simple(Operator):
    """Trace edges from selected mesh to active sketch plane"""

    bl_idname = "view3d.slvs_trace_edge_simple"
    bl_label = "Trace Selected Edges"
    bl_options = {"UNDO"}

    @classmethod
    def poll(cls, context):
        # Check if there's an active sketch and any mesh object in the scene
        has_mesh = any(obj.type == 'MESH' for obj in context.scene.objects)
        return (context.scene.sketcher.active_sketch is not None and has_mesh)

    def execute(self, context: Context):
        sse = context.scene.sketcher.entities
        sketch = context.scene.sketcher.active_sketch
        
        if not sketch:
            self.report({'ERROR'}, "No active sketch found")
            return {'CANCELLED'}
        
        # Find any mesh object in edit mode with selected edges
        target_obj = None
        selected_edges = []
        
        # Debug: Log all objects and their modes
        logger.debug("Checking objects for Edit mode meshes:")
        for obj in context.scene.objects:
            logger.debug(f"  Object: {obj.name}, Type: {obj.type}, Mode: {obj.mode}")
            if obj.type == 'MESH' and obj.mode == 'EDIT':
                # Get the mesh data - need to ensure we're getting the evaluated mesh
                bpy.context.view_layer.update()
                
                # Use bmesh to get edit mode selection data
                bm = bmesh.from_edit_mesh(obj.data)
                
                # Get selected edges from bmesh
                selected_bmesh_edges = [e for e in bm.edges if e.select]
                logger.debug(f"  Found {len(selected_bmesh_edges)} selected edges in {obj.name}")
                
                if selected_bmesh_edges:
                    target_obj = obj
                    selected_edges = selected_bmesh_edges
                    break
        
        if not target_obj:
            # More detailed error message
            edit_meshes = [obj.name for obj in context.scene.objects if obj.type == 'MESH' and obj.mode == 'EDIT']
            if edit_meshes:
                self.report({'ERROR'}, f"Found mesh(es) in Edit mode ({', '.join(edit_meshes)}) but no edges selected")
            else:
                self.report({'ERROR'}, "No mesh objects in Edit mode found. Please enter Edit mode and select edges")
            return {'CANCELLED'}
            
        if not selected_edges:
            self.report({'ERROR'}, "No edges selected. Please select edges in Edit mode")
            return {'CANCELLED'}
        
        traced_count = 0
        for edge in selected_edges:
            try:
                # Get edge vertices (bmesh edge has verts list)
                v1 = edge.verts[0]
                v2 = edge.verts[1]
                
                # Transform vertices to world coordinates
                v1_world = target_obj.matrix_world @ v1.co
                v2_world = target_obj.matrix_world @ v2.co
                
                # Transform to sketch plane coordinates
                v1_sketch = world_point_to_workplane_2d(v1_world, sketch.wp)
                v2_sketch = world_point_to_workplane_2d(v2_world, sketch.wp)
                
                # Create 2D points and line in sketch
                p1 = sse.add_point_2d(v1_sketch, sketch)
                p2 = sse.add_point_2d(v2_sketch, sketch)
                line = sse.add_line_2d(p1, p2, sketch)
                
                # Mark all entities as traced and store source info
                for entity in [p1, p2, line]:
                    entity.traced = True
                    entity.trace_source_object = target_obj.name
                    entity.trace_source_element = edge.index
                
                ignore_hover(p1)
                ignore_hover(p2)
                ignore_hover(line)
                traced_count += 1
                
            except Exception as e:
                logger.error(f"Failed to trace edge {edge.index}: {e}")
                continue
        
        if traced_count > 0:
            self.report({'INFO'}, f"Traced {traced_count} edges to sketch")
            context.area.tag_redraw()
            return {'FINISHED'}
        else:
            self.report({'ERROR'}, "Failed to trace any edges")
            return {'CANCELLED'}


def register():
    bpy.utils.register_class(View3D_OT_slvs_trace_vertex_simple)
    bpy.utils.register_class(View3D_OT_slvs_trace_edge_simple)


def unregister():
    bpy.utils.unregister_class(View3D_OT_slvs_trace_vertex_simple)
    bpy.utils.unregister_class(View3D_OT_slvs_trace_edge_simple)