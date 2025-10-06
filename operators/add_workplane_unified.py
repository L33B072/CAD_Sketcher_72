import logging

import bpy
from bpy.types import Operator, Context
from bpy.props import StringProperty
from bpy.utils import register_classes_factory

from ..declarations import Operators

logger = logging.getLogger(__name__)


class View3D_OT_slvs_show_standard_workplane(Operator):
    """Make a standard workplane visible for sketching"""

    bl_idname = "view3d.slvs_show_standard_workplane"
    bl_label = "Show Standard Workplane"
    bl_description = "Make a standard workplane (XY, XZ, YZ) visible"
    bl_options = {"REGISTER", "UNDO"}
    
    plane: StringProperty(
        name="Plane",
        description="Which standard plane to show",
        default="XY"
    )

    def execute(self, context: Context):
        """Make the appropriate standard workplane visible"""
        sse = context.scene.sketcher.entities
        
        # Ensure origin elements exist
        sse.ensure_origin_elements(context)
        
        # Get the appropriate origin workplane
        if self.plane == 'XY':
            target = sse.origin_plane_XY
        elif self.plane == 'XZ':
            target = sse.origin_plane_XZ
        elif self.plane == 'YZ':
            target = sse.origin_plane_YZ
        else:
            self.report({'ERROR'}, f"Unknown plane type: {self.plane}")
            return {'CANCELLED'}
            
        if target:
            target.visible = True
            logger.debug(f"Made {self.plane} standard workplane visible: {target}")
            self.report({'INFO'}, f"{self.plane} workplane is now visible and ready for sketch creation")
            context.area.tag_redraw()
            return {'FINISHED'}
        else:
            self.report({'ERROR'}, f"Failed to access {self.plane} standard workplane")
            return {'CANCELLED'}


class View3D_OT_slvs_add_workplane_menu(Operator):
    """Menu to choose workplane creation method"""

    bl_idname = Operators.AddWorkPlaneUnified
    bl_label = "Add Workplane"
    bl_description = "Menu to choose workplane creation method"
    bl_options = {"REGISTER", "UNDO"}

    def draw(self, context):
        """Draw the menu options"""
        layout = self.layout
        layout.label(text="Choose Workplane Type:")
        
        col = layout.column(align=True)
        col.label(text="Standard Planes (at origin):")
        row = col.row(align=True)
        op = row.operator("view3d.slvs_show_standard_workplane", text="XY Plane")
        op.plane = 'XY'
        op = row.operator("view3d.slvs_show_standard_workplane", text="XZ Plane")
        op.plane = 'XZ'
        op = row.operator("view3d.slvs_show_standard_workplane", text="YZ Plane")
        op.plane = 'YZ'
        
        col.separator()
        col.label(text="Custom Workplanes:")
        col.operator(Operators.AddWorkPlaneFace, text="From Face", icon='FACESEL')
        col.operator(Operators.AddWorkPlane, text="Custom Placement", icon='EMPTY_AXIS')

    def invoke(self, context: Context, event):
        """Show the menu dialog"""
        wm = context.window_manager
        return wm.invoke_props_dialog(self, width=400)

    def execute(self, context: Context):
        """Nothing to execute - the menu just calls other operators"""
        return {'FINISHED'}


register, unregister = register_classes_factory((
    View3D_OT_slvs_show_standard_workplane,
    View3D_OT_slvs_add_workplane_menu,
))