import logging

import bpy
from bpy.types import Operator, Context
from bpy.props import EnumProperty

from ..declarations import Operators
from .utilities import activate_sketch, switch_sketch_mode


logger = logging.getLogger(__name__)


class View3D_OT_slvs_add_sketch_plane(Operator):
    """Add a sketch on a standard plane (XY, XZ, YZ) without making the workplane visible"""

    bl_idname = "view3d.slvs_add_sketch_plane"
    bl_label = "Add Sketch on Standard Plane"
    bl_options = {"UNDO"}

    plane: EnumProperty(
        name="Plane",
        description="Which standard plane to create sketch on",
        items=[
            ('XY', "XY Plane", "XY plane at origin"),
            ('XZ', "XZ Plane", "XZ plane at origin"),
            ('YZ', "YZ Plane", "YZ plane at origin"),
        ],
        default='XY'
    )

    def execute(self, context: Context):
        sse = context.scene.sketcher.entities
        
        # Ensure origin elements exist
        sse.ensure_origin_elements(context)
        
        # Get the appropriate origin workplane
        if self.plane == 'XY':
            wp = sse.origin_plane_XY
        elif self.plane == 'XZ':
            wp = sse.origin_plane_XZ
        elif self.plane == 'YZ':
            wp = sse.origin_plane_YZ
        else:
            self.report({'ERROR'}, f"Unknown plane type: {self.plane}")
            return {'CANCELLED'}
            
        if not wp:
            self.report({'ERROR'}, f"Failed to access {self.plane} standard workplane")
            return {'CANCELLED'}

        # Prepare for sketch creation
        bpy.ops.ed.undo_push(message="Ensure Origin Elements")
        context.scene.sketcher.show_origin = True

        # Create sketch on the workplane (keep workplane invisible)
        sketch = sse.add_sketch(wp)

        # Add point at origin
        p = sse.add_point_2d((0.0, 0.0), sketch)
        p.fixed = True

        # This will properly switch to sketch mode and activate the sketch
        activate_sketch(context, sketch.slvs_index, self)
        
        logger.debug(f"Created sketch on {self.plane} plane: {sketch}")
        self.report({'INFO'}, f"Created sketch on {self.plane} plane")
        
        return {'FINISHED'}


def register():
    bpy.utils.register_class(View3D_OT_slvs_add_sketch_plane)


def unregister():
    bpy.utils.unregister_class(View3D_OT_slvs_add_sketch_plane)