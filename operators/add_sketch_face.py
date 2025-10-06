import logging

import bpy
from bpy.types import Operator, Context, Event

from ..model.types import SlvsWorkplane
from ..declarations import Operators
from ..stateful_operator.utilities.register import register_stateops_factory
from ..stateful_operator.state import state_from_args
from .base_3d import Operator3d
from .utilities import activate_sketch, switch_sketch_mode, ignore_hover
from ..stateful_operator.utilities.geometry import get_evaluated_obj
from .add_workplane import get_face_orientation


logger = logging.getLogger(__name__)


class View3D_OT_slvs_add_sketch_face(Operator, Operator3d):
    """Add a sketch directly from a face selection - creates workplane and sketch in one step"""

    bl_idname = "view3d.slvs_add_sketch_face"
    bl_label = "Add Sketch from Face"
    bl_options = {"UNDO"}

    sketch_face_state_doc = (
        "Face",
        "Pick a mesh face to create a sketch on.",
    )

    states = (
        state_from_args(
            sketch_face_state_doc[0],
            description=sketch_face_state_doc[1],
            use_create=False,
            pointer="face",
            types=(bpy.types.MeshPolygon,),
            interactive=True,
        ),
    )

    def prepare_origin_elements(self, context):
        context.scene.sketcher.entities.ensure_origin_elements(context)
        return True

    def init(self, context: Context, event: Event):
        # We need to stay in object mode for face selection, but prepare for sketch mode
        self.prepare_origin_elements(context)
        bpy.ops.ed.undo_push(message="Ensure Origin Elements")
        context.scene.sketcher.show_origin = True
        return True

    def create_workplane_from_face(self, context: Context):
        """Create a workplane from the selected face (similar to add_workplane_face)"""
        sse = context.scene.sketcher.entities

        ob_name, face_index = self.get_state_pointer(index=0, implicit=True)
        ob = get_evaluated_obj(context, bpy.data.objects[ob_name])
        mesh = ob.data
        face = mesh.polygons[face_index]

        mat_obj = ob.matrix_world
        quat = get_face_orientation(mesh, face)
        quat.rotate(mat_obj)
        pos = mat_obj @ face.center
        origin = sse.add_point_3d(pos)
        nm = sse.add_normal_3d(quat)

        wp = sse.add_workplane(origin, nm)
        ignore_hover(wp)
        # Keep workplane invisible - user doesn't need to see it
        wp.visible = False
        return wp

    def main(self, context: Context):
        sse = context.scene.sketcher.entities
        
        # Create workplane from selected face
        try:
            wp = self.create_workplane_from_face(context)
        except Exception as e:
            self.report({'ERROR'}, f"Failed to create workplane from face: {str(e)}")
            return False
        
        # Create sketch on the workplane
        sketch = sse.add_sketch(wp)

        # Add point at origin
        p = sse.add_point_2d((0.0, 0.0), sketch)
        p.fixed = True

        # Store the sketch for activation in fini()
        self.target = sketch
        return True

    def fini(self, context: Context, succeed: bool):
        context.scene.sketcher.show_origin = False
        
        if succeed and hasattr(self, "target"):
            logger.debug("Add: {}".format(self.target))
            # Activate the sketch now that the stateful operator is finishing
            activate_sketch(context, self.target.slvs_index, self)
        elif not succeed:
            # Reset to object mode if sketch creation failed
            if context.scene.sketcher.active_sketch:
                activate_sketch(context, -1, self)


register, unregister = register_stateops_factory((View3D_OT_slvs_add_sketch_face,))