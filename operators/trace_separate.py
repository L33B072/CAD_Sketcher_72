import logging

import bpy
from bpy.types import Operator, Context, Event
from mathutils import Vector

from ..model.types import SlvsSketch
from ..declarations import Operators
from ..stateful_operator.utilities.register import register_stateops_factory
from ..stateful_operator.state import state_from_args
from .base_3d import Operator3d
from .utilities import ignore_hover
from ..stateful_operator.utilities.geometry import get_evaluated_obj


logger = logging.getLogger(__name__)


def world_point_to_workplane_2d(world_point: Vector, workplane) -> Vector:
    """Convert a 3D world point to 2D workplane coordinates"""
    # Use the same method as get_pos_2d in utilities/view.py
    if not workplane or not hasattr(workplane, 'matrix_basis'):
        raise Exception("Invalid workplane")
    
    # Transform the world point to workplane local coordinates
    local_point = workplane.matrix_basis.inverted() @ world_point
    
    # Return 2D coordinates (X and Y components)
    return Vector((local_point.x, local_point.y))


class View3D_OT_slvs_trace_vertex(Operator, Operator3d):
    """Trace vertices from existing geometry onto the active sketch plane"""

    bl_idname = "view3d.slvs_trace_vertex"
    bl_label = "Trace Vertex"
    bl_options = {"UNDO"}

    trace_state_doc = (
        "Vertex",
        "Pick vertices to trace onto the sketch plane.",
    )

    states = (
        state_from_args(
            trace_state_doc[0],
            description=trace_state_doc[1],
            use_create=False,
            pointer="vertex",
            types=(bpy.types.MeshVertex,),
            interactive=True,
        ),
    )

    @classmethod
    def poll(cls, context):
        return context.scene.sketcher.active_sketch is not None

    def init(self, context: Context, event: Event):
        self.active_sketch = context.scene.sketcher.active_sketch
        if not self.active_sketch:
            self.report({'ERROR'}, "No active sketch found")
            return False
        return True

    def main(self, context: Context):
        sse = context.scene.sketcher.entities
        sketch = self.active_sketch
        
        try:
            ob_name, vertex_index = self.get_state_pointer(index=0, implicit=True)
            logger.debug(f"Tracing vertex {vertex_index} from object {ob_name}")
            ob = get_evaluated_obj(context, bpy.data.objects[ob_name])
            mesh = ob.data
            logger.debug(f"Mesh has {len(mesh.vertices)} vertices")
        except Exception as e:
            logger.error(f"Failed to get vertex data: {e}")
            self.report({'ERROR'}, f"Failed to get vertex data: {e}")
            return False
        
        vertex = mesh.vertices[vertex_index]
        world_pos = ob.matrix_world @ vertex.co
        sketch_pos = world_point_to_workplane_2d(world_pos, sketch.wp)
        
        point_2d = sse.add_point_2d(sketch_pos, sketch)
        ignore_hover(point_2d)
        
        self.report({'INFO'}, f"Traced vertex to sketch at ({sketch_pos.x:.3f}, {sketch_pos.y:.3f})")
        logger.debug(f"Created traced point: {point_2d}")
        
        return True

    def fini(self, context: Context, succeed: bool):
        if succeed:
            context.area.tag_redraw()


class View3D_OT_slvs_trace_edge(Operator, Operator3d):
    """Trace edges from existing geometry onto the active sketch plane"""

    bl_idname = "view3d.slvs_trace_edge"
    bl_label = "Trace Edge"
    bl_options = {"UNDO"}

    trace_state_doc = (
        "Edge",
        "Pick edges to trace onto the sketch plane.",
    )

    states = (
        state_from_args(
            trace_state_doc[0],
            description=trace_state_doc[1],
            use_create=False,
            pointer="edge",
            types=(bpy.types.MeshEdge,),
            interactive=True,
        ),
    )

    @classmethod
    def poll(cls, context):
        return context.scene.sketcher.active_sketch is not None

    def init(self, context: Context, event: Event):
        self.active_sketch = context.scene.sketcher.active_sketch
        if not self.active_sketch:
            self.report({'ERROR'}, "No active sketch found")
            return False
        return True

    def main(self, context: Context):
        sse = context.scene.sketcher.entities
        sketch = self.active_sketch
        
        ob_name, edge_index = self.get_state_pointer(index=0, implicit=True)
        ob = get_evaluated_obj(context, bpy.data.objects[ob_name])
        mesh = ob.data
        
        edge = mesh.edges[edge_index]
        v1_world = ob.matrix_world @ mesh.vertices[edge.vertices[0]].co
        v2_world = ob.matrix_world @ mesh.vertices[edge.vertices[1]].co
        
        v1_sketch = world_point_to_workplane_2d(v1_world, sketch.wp)
        v2_sketch = world_point_to_workplane_2d(v2_world, sketch.wp)
        
        p1 = sse.add_point_2d(v1_sketch, sketch)
        p2 = sse.add_point_2d(v2_sketch, sketch)
        line = sse.add_line_2d(p1, p2, sketch)
        
        ignore_hover(p1)
        ignore_hover(p2)
        ignore_hover(line)
        
        self.report({'INFO'}, f"Traced edge to sketch")
        logger.debug(f"Created traced line: {line}")
        
        return True

    def fini(self, context: Context, succeed: bool):
        if succeed:
            context.area.tag_redraw()


register, unregister = register_stateops_factory((View3D_OT_slvs_trace_vertex, View3D_OT_slvs_trace_edge))