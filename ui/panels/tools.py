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

        # Sketching - Main tools (prominent placement)
        layout.label(text="Sketching:")
        col = layout.column(align=True)
        
        # Quick sketch creation on standard planes
        row = col.row(align=True)
        op = row.operator(declarations.Operators.AddSketchPlane, text="XY")
        op.plane = 'XY'
        op = row.operator(declarations.Operators.AddSketchPlane, text="XZ")
        op.plane = 'XZ'
        op = row.operator(declarations.Operators.AddSketchPlane, text="YZ")
        op.plane = 'YZ'
        
        # Sketch from face
        col.operator(declarations.Operators.AddSketchFace, text="Sketch from Face", icon='FACESEL')
        
        # Original sketch operator (requires existing workplane)
        col.operator(declarations.Operators.AddSketch, text="Sketch on Workplane")
        
        # Trace geometry tools (only when sketch is active)
        if context.scene.sketcher.active_sketch:
            col.separator()
            row = col.row(align=True)
            row.operator(declarations.Operators.TraceVertexSimple, text="Trace Vertex", icon='VERTEXSEL')
            row.operator(declarations.Operators.TraceEdgeSimple, text="Trace Edge", icon='EDGESEL')

        layout.separator()

        # Constraints
        layout.label(text="Constraints:")
        col = layout.column(align=True)

        for op in declarations.ConstraintOperators:
            col.operator(op, icon_value=icon_manager.get_constraint_icon(op))

        layout.separator()

        # Advanced Workplane Tools (for users who need direct workplane access)
        layout.label(text="Workplane Tools:")
        col = layout.column(align=True)
        col.operator(declarations.Operators.AddWorkPlaneUnified, text="Add Workplane (Menu)")
        col.operator(declarations.Operators.AddWorkPlaneFace, text="Workplane from Face")
        col.operator(declarations.Operators.AddWorkPlane, text="Custom Workplane")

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
