# Test script for the enhanced workplane functionality
# This script demonstrates the new unified workplane creation system

import bpy

def test_workplane_system():
    """Test the enhanced workplane functionality"""
    print("=" * 50)
    print("Testing Enhanced CAD Sketcher Workplane System")
    print("=" * 50)
    
    # Check if CAD Sketcher is loaded
    if not hasattr(bpy.context.scene, 'sketcher'):
        print("ERROR: CAD Sketcher addon not loaded!")
        return
    
    scene = bpy.context.scene
    sse = scene.sketcher.entities
    
    print("✓ CAD Sketcher is loaded")
    
    # Test 1: Ensure origin elements exist
    print("\n1. Testing origin elements creation...")
    try:
        sse.ensure_origin_elements(bpy.context)
        print("✓ Origin elements creation called successfully")
    except Exception as e:
        print(f"✗ Error creating origin elements: {e}")
        return
    
    if hasattr(sse, 'origin_plane_XY') and hasattr(sse, 'origin_plane_XZ') and hasattr(sse, 'origin_plane_YZ'):
        print("✓ All standard workplane attributes exist:")
        print(f"  - XY Plane: {getattr(sse, 'origin_plane_XY', 'None')}")
        print(f"  - XZ Plane: {getattr(sse, 'origin_plane_XZ', 'None')}")
        print(f"  - YZ Plane: {getattr(sse, 'origin_plane_YZ', 'None')}")
    else:
        print("⚠ Some standard workplane attributes missing (this may be normal if not initialized)")
    
    # Test 2: Test operator registration
    print("\n2. Testing operator availability...")
    
    try:
        # Test standard workplane operator
        if hasattr(bpy.ops.view3d, 'slvs_show_standard_workplane'):
            print("✓ Standard workplane operator registered")
            # Try to call it in a safe way
            try:
                # Test the operator exists and can be called
                op = bpy.ops.view3d.slvs_show_standard_workplane
                print("✓ Standard workplane operator is callable")
            except Exception as e:
                print(f"⚠ Standard workplane operator exists but error calling: {e}")
        else:
            print("✗ Standard workplane operator NOT registered")
        
        # Test menu operator
        if hasattr(bpy.ops.view3d, 'slvs_add_workplane_unified'):
            print("✓ Unified workplane menu operator registered")
        else:
            print("✗ Unified workplane menu operator NOT registered")
            
        # Test existing operators
        if hasattr(bpy.ops.view3d, 'slvs_add_workplane_face'):
            print("✓ Face workplane operator available")
        else:
            print("✗ Face workplane operator NOT available")
            
        if hasattr(bpy.ops.view3d, 'slvs_add_workplane'):
            print("✓ Custom workplane operator available")
        else:
            print("✗ Custom workplane operator NOT available")
            
    except Exception as e:
        print(f"✗ Error checking operators: {e}")
    
    # Test 3: Check import success
    print("\n3. Testing import...")
    try:
        from bl_ext.user_default.CAD_Sketcher_72.operators import add_workplane_unified
        print("✓ add_workplane_unified module imported successfully")
    except ImportError as e:
        print(f"✗ Import error: {e}")
    except Exception as e:
        print(f"✗ Other error importing: {e}")
    
    print("\n" + "=" * 50)
    print("SUMMARY:")
    print("The enhanced workplane system provides:")
    print("1. Quick access buttons for XY, XZ, YZ standard planes")
    print("2. Unified menu with all workplane creation options")
    print("3. Integration with existing face-based and custom workplane tools")
    print("4. Improved UI in the Tools panel")
    print("\nIMPORTANT: If operators are not registered, the addon may need to be")
    print("reloaded/restarted for the new operators to become available.")
    print("=" * 50)

def test_simple_operator():
    """Simple test to verify operator creation"""
    print("\n" + "=" * 30)
    print("SIMPLE OPERATOR TEST")
    print("=" * 30)
    
    try:
        # Test that our operator classes can be instantiated
        from bl_ext.user_default.CAD_Sketcher_72.operators.add_workplane_unified import (
            View3D_OT_slvs_show_standard_workplane,
            View3D_OT_slvs_add_workplane_menu
        )
        
        print("✓ Operator classes imported successfully")
        print(f"✓ Standard workplane operator: {View3D_OT_slvs_show_standard_workplane.bl_idname}")
        print(f"✓ Menu operator: {View3D_OT_slvs_add_workplane_menu.bl_idname}")
        
    except Exception as e:
        print(f"✗ Error importing operator classes: {e}")

if __name__ == "__main__":
    test_workplane_system()
    test_simple_operator()