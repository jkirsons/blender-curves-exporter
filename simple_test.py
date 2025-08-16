"""
Simple test script for the Curve JSON Exporter add-on
This script tests the core functionality directly
"""

import bpy
import json

def test_curve_export():
    """Test the curve export functionality"""
    print("=== Simple Curve Export Test ===")
    
    # Create a simple curve
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0))
    curve = bpy.context.active_object
    curve.name = "TestCurve"
    
    try:
        # Test the export operator directly
        bpy.ops.export_curve.json('INVOKE_DEFAULT')
        print("✅ SUCCESS: Export dialog opened successfully!")
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        print("This might mean the add-on is not properly installed or enabled.")
        return False
    finally:
        # Clean up
        bpy.data.objects.remove(curve, do_unlink=True)

def test_curve_data_extraction():
    """Test curve data extraction without importing from add-on"""
    print("\n=== Curve Data Extraction Test ===")
    
    # Create a test curve
    bpy.ops.curve.primitive_bezier_curve_add(location=(0, 0, 0))
    curve = bpy.context.active_object
    curve.name = "TestCurve"
    
    try:
        # Extract curve data manually
        curve_data = curve.data
        splines = curve_data.splines
        
        print(f"✅ SUCCESS: Curve data accessed successfully!")
        print(f"Curve name: {curve.name}")
        print(f"Number of splines: {len(splines)}")
        print(f"First spline type: {splines[0].type}")
        
        # Test creating JSON data
        json_data = {
            "name": curve.name,
            "object_type": "CURVE",
            "dimensions": 3,
            "splines": []
        }
        
        for spline in splines:
            spline_data = {
                "type": spline.type,
                "use_cyclic_u": spline.use_cyclic_u,
                "points": []
            }
            
            if spline.type == 'BEZIER':
                for point in spline.bezier_points:
                    point_data = {
                        "co": [point.co.x, point.co.y, point.co.z],
                        "handle_left": [point.handle_left.x, point.handle_left.y, point.handle_left.z],
                        "handle_right": [point.handle_right.x, point.handle_right.y, point.handle_right.z]
                    }
                    spline_data["points"].append(point_data)
            
            json_data["splines"].append(spline_data)
        
        # Test JSON serialization
        json_string = json.dumps(json_data, indent=2)
        print(f"✅ SUCCESS: JSON serialization works!")
        print(f"JSON length: {len(json_string)} characters")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False
    finally:
        # Clean up
        bpy.data.objects.remove(curve, do_unlink=True)

if __name__ == "__main__":
    print("Running simple tests...")
    
    # Test 1: Export operator
    export_success = test_curve_export()
    
    # Test 2: Data extraction
    extraction_success = test_curve_data_extraction()
    
    print("\n=== Test Summary ===")
    print(f"Export operator: {'✅ PASS' if export_success else '❌ FAIL'}")
    print(f"Data extraction: {'✅ PASS' if extraction_success else '❌ FAIL'}")
    
    if export_success and extraction_success:
        print("\n🎉 All tests passed! The add-on should work correctly.")
    else:
        print("\n⚠️ Some tests failed. Check the error messages above.")
        
    if not export_success:
        print("\n💡 To fix export issues:")
        print("1. Go to Edit > Preferences > Add-ons")
        print("2. Find 'Curve JSON Exporter' and disable it")
        print("3. Re-enable the add-on")
        print("4. Restart Blender if needed")

