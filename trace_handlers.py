import logging
import bpy
from bpy.app.handlers import persistent
from mathutils import Vector

from .handlers import add_builtin_handler

logger = logging.getLogger(__name__)


def world_point_to_workplane_2d(world_point: Vector, workplane) -> Vector:
    """Convert a 3D world point to 2D workplane coordinates"""
    if not workplane or not hasattr(workplane, 'matrix_basis'):
        raise Exception("Invalid workplane")
    
    local_point = workplane.matrix_basis.inverted() @ world_point
    return Vector((local_point.x, local_point.y))


@persistent
def update_traced_entities(scene):
    """Update traced entities when their source mesh geometry changes"""
    try:
        # Get all sketches in the scene
        sse = scene.sketcher.entities
        
        updated_count = 0
        for sketch in sse.sketches:
            # Check all entities in this sketch
            for entity_collection in [sse.points_2d, sse.lines_2d]:
                for entity in entity_collection:
                    if not entity.traced or not entity.trace_source_object:
                        continue
                    
                    # Find the source object
                    source_obj = scene.objects.get(entity.trace_source_object)
                    if not source_obj or source_obj.type != 'MESH':
                        logger.warning(f"Source object {entity.trace_source_object} not found or not a mesh")
                        continue
                    
                    try:
                        # Update based on entity type
                        if hasattr(entity, 'co'):  # Point2D
                            updated_count += update_traced_point(entity, source_obj, sketch)
                        elif hasattr(entity, 'p1') and hasattr(entity, 'p2'):  # Line2D
                            updated_count += update_traced_line(entity, source_obj, sketch)
                            
                    except Exception as e:
                        logger.error(f"Failed to update traced entity {entity.name}: {e}")
                        continue
        
        if updated_count > 0:
            logger.debug(f"Updated {updated_count} traced entities")
            
    except Exception as e:
        logger.error(f"Error in update_traced_entities handler: {e}")


def update_traced_point(point_entity, source_obj, sketch):
    """Update a traced point's position based on source vertex"""
    try:
        mesh = source_obj.data
        vertex_index = point_entity.trace_source_element
        
        # Validate vertex index
        if vertex_index < 0 or vertex_index >= len(mesh.vertices):
            logger.warning(f"Invalid vertex index {vertex_index} for {source_obj.name}")
            return 0
        
        # Get current vertex position
        vertex = mesh.vertices[vertex_index]
        world_pos = source_obj.matrix_world @ vertex.co
        
        # Transform to sketch plane coordinates
        sketch_pos = world_point_to_workplane_2d(world_pos, sketch.wp)
        
        # Update point position if it changed
        current_pos = Vector((point_entity.co[0], point_entity.co[1]))
        if (sketch_pos - current_pos).length > 1e-6:  # Small tolerance for floating point
            point_entity.co = sketch_pos
            return 1
            
    except Exception as e:
        logger.error(f"Failed to update traced point: {e}")
    
    return 0


def update_traced_line(line_entity, source_obj, sketch):
    """Update a traced line's endpoints based on source edge"""
    try:
        mesh = source_obj.data
        edge_index = line_entity.trace_source_element
        
        # Validate edge index
        if edge_index < 0 or edge_index >= len(mesh.edges):
            logger.warning(f"Invalid edge index {edge_index} for {source_obj.name}")
            return 0
        
        # Get edge vertices
        edge = mesh.edges[edge_index]
        v1 = mesh.vertices[edge.vertices[0]]
        v2 = mesh.vertices[edge.vertices[1]]
        
        # Transform to world coordinates
        v1_world = source_obj.matrix_world @ v1.co
        v2_world = source_obj.matrix_world @ v2.co
        
        # Transform to sketch plane coordinates
        v1_sketch = world_point_to_workplane_2d(v1_world, sketch.wp)
        v2_sketch = world_point_to_workplane_2d(v2_world, sketch.wp)
        
        # Update line endpoints if they changed
        updates = 0
        if hasattr(line_entity.p1, 'co'):
            current_p1 = Vector((line_entity.p1.co[0], line_entity.p1.co[1]))
            if (v1_sketch - current_p1).length > 1e-6:
                line_entity.p1.co = v1_sketch
                updates += 1
                
        if hasattr(line_entity.p2, 'co'):
            current_p2 = Vector((line_entity.p2.co[0], line_entity.p2.co[1]))
            if (v2_sketch - current_p2).length > 1e-6:
                line_entity.p2.co = v2_sketch
                updates += 1
        
        return updates
        
    except Exception as e:
        logger.error(f"Failed to update traced line: {e}")
    
    return 0


def register_trace_handlers():
    """Register handlers for automatic traced entity updates"""
    add_builtin_handler("depsgraph_update_post", update_traced_entities)
    logger.info("Registered traced entity update handlers")


def unregister_trace_handlers():
    """Unregister trace handlers"""
    # Note: Handlers are automatically unregistered by the handler system
    logger.info("Unregistered traced entity update handlers")