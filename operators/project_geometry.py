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


class View3D_OT_slvs_trace_geometry(Operator, Operator3d):
    """Trace vertices or edges from existing geometry onto the active sketch plane"""

    bl_idname = "view3d.slvs_trace_geometry"
    bl_label = "Trace Geometry to Sketch"
    bl_options = {"UNDO"}

    trace_state_doc = (
        "Vertex/Edge",
        "Pick vertices or edges to trace onto the sketch plane.",
    )

    states = (
        state_from_args(
            trace_state_doc[0],
            description=trace_state_doc[1],
            use_create=False,
            pointer="geometry",
            types=(bpy.types.MeshVertex, bpy.types.MeshEdge),
            interactive=True,
        ),
    )

    @classmethod
    def poll(cls, context):
        # Only available when we have an active sketch
        return context.scene.sketcher.active_sketch is not None

    def init(self, context: Context, event: Event):
        self.active_sketch = context.scene.sketcher.active_sketch
        if not self.active_sketch:
            self.report({'ERROR'}, "No active sketch found")
            return False
        return True

    def trace_point_to_sketch_plane(self, world_point: Vector, sketch: SlvsSketch) -> Vector:
        """Trace a 3D world point onto the sketch plane and return 2D sketch coordinates"""
        wp = sketch.wp
        
        # Safety check
        if not wp or not wp.p1 or not wp.nm:
            raise Exception("Invalid workplane data")
        
        # Get workplane transformation using the matrix_basis property
        wp_matrix_inv = wp.matrix_basis.inverted()
        
        # Transform world point to workplane coordinate system
        local_point = wp_matrix_inv @ world_point
        
        # Return 2D coordinates (X and Y components)
        return Vector((local_point.x, local_point.y))

    def main(self, context: Context):
        sse = context.scene.sketcher.entities
        sketch = self.active_sketch
        
        # Get the selected mesh element
        ob_name, element_index = self.get_state_pointer(index=0, implicit=True)
        ob = get_evaluated_obj(context, bpy.data.objects[ob_name])
        mesh = ob.data
        
        # Get the data type from the state
        data = self._state_data[0]
        element_type = data["type"]
        
        if element_type == bpy.types.MeshVertex:
            # Trace vertex to sketch plane
            vertex = mesh.vertices[element_index]
            world_pos = ob.matrix_world @ vertex.co
            sketch_pos = self.trace_point_to_sketch_plane(world_pos, sketch)
            
            # Create 2D point in sketch
            point_2d = sse.add_point_2d(sketch_pos, sketch)
            ignore_hover(point_2d)
            
            self.report({'INFO'}, f"Traced vertex to sketch at ({sketch_pos.x:.3f}, {sketch_pos.y:.3f})")
            logger.debug(f"Created traced point: {point_2d}")
            
        elif element_type == bpy.types.MeshEdge:
            # Trace edge to sketch plane
            edge = mesh.edges[element_index]
            v1_world = ob.matrix_world @ mesh.vertices[edge.vertices[0]].co
            v2_world = ob.matrix_world @ mesh.vertices[edge.vertices[1]].co
            
            v1_sketch = self.trace_point_to_sketch_plane(v1_world, sketch)
            v2_sketch = self.trace_point_to_sketch_plane(v2_world, sketch)
            
            # Create 2D points and line in sketch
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
            # Force redraw to show the new sketch entities
            context.area.tag_redraw()


register, unregister = register_stateops_factory((View3D_OT_slvs_trace_geometry,))