from bpy.types import Context

from .. import declarations
from .. import icon_manager
from ...utilities.preferences import is_experimental
from . import VIEW3D_PT_sketcher_base


class VIEW3D_PT_sketcher_tools(VIEW3D_PT_sketcher_base):
    """
    Tools Menu: List of useful tools for sketching
    """

    bl_label = "Tools"
    bl_idname = declarations.Panels.SketcherTools
    bl_options = {"DEFAULT_CLOSED"}

    def draw(self, context: Context):
        layout = self.layout

        # Constraints
        layout.label(text="Constraints:")
        col = layout.column(align=True)

        for op in declarations.ConstraintOperators:
            col.operator(op, icon_value=icon_manager.get_constraint_icon(op))

        layout.separator()

        # Workplanes
        layout.label(text="Workplanes:")
        col = layout.column(align=True)
        col.operator(declarations.Operators.AddWorkPlaneUnified, text="Add Workplane (Menu)")
        
        # Quick access to standard planes
        row = col.row(align=True)
        op = row.operator("view3d.slvs_show_standard_workplane", text="XY")
        op.plane = 'XY'
        op = row.operator("view3d.slvs_show_standard_workplane", text="XZ") 
        op.plane = 'XZ'
        op = row.operator("view3d.slvs_show_standard_workplane", text="YZ")
        op.plane = 'YZ'
        
        # Other workplane tools
        col.operator(declarations.Operators.AddWorkPlaneFace, text="From Face")
        col.operator(declarations.Operators.AddWorkPlane, text="Custom")
        
        col.separator()
        col.operator(declarations.Operators.AddSketch, text="Add Sketch")

        layout.separator()

        # Drawing
        layout.label(text="Drawing:")
        layout.prop(context.scene.sketcher, "use_construction")

        # Node modifier operators
        if is_experimental():
            layout.label(text="Node Tools:")
            col = layout.column(align=True)
            #col.operator(declarations.Operators.NodeFill)
            col.operator(declarations.Operators.NodeExtrude)
            col.operator(declarations.Operators.NodeArrayLinear)
