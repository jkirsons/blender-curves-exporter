# Godot Blender Curve Importer

This Godot GDScript importer allows you to import curves exported from Blender using the Curve JSON Exporter addon and create Curve3D nodes in your Godot scene.

## Files

- `blender_curve_importer.gd` - Main importer class
- `curve_import_example.gd` - Example usage script
- `GODOT_README.md` - This documentation

## Setup

1. **Install the Blender Addon**: First, install the Curve JSON Exporter addon in Blender (from the `__init__.py` file in this repository).

2. **Export Curves from Blender**:
   - In Blender, go to File > Export > Curve JSON (.json)
   - Select the curves you want to export
   - Save the JSON file

3. **Import in Godot**:
   - Copy the `blender_curve_importer.gd` file to your Godot project
   - Use the importer in your scene

## Usage

### Basic Usage

```gdscript
# Create an instance of the importer
var importer = BlenderCurveImporter.new()

# Import all curves from a JSON file
importer.import_curves_from_json("res://curves.json")

# Import specific curves only
importer.import_curves_from_json("res://curves.json", ["Curve1", "Curve2"])
```

### Using the Example Script

1. Attach `curve_import_example.gd` to a Node3D in your scene
2. Set the `json_file_path` export variable to point to your JSON file
3. Optionally set `curves_to_import` to specify which curves to import
4. The script will automatically import curves when the scene starts

### Advanced Usage

```gdscript
# Create importer with custom settings
var importer = BlenderCurveImporter.new()
importer.create_parent_node = true
importer.parent_node_name = "MyCurves"

# Connect to signals
importer.import_completed.connect(func(count): print("Imported ", count, " curves"))
importer.import_failed.connect(func(error): print("Import failed: ", error))

# Import curves
importer.import_curves_from_json("res://curves.json")

# Access imported curves
var curves = importer.get_imported_curves()
for curve in curves:
    print("Curve length: ", curve.get_baked_length())
```

## JSON Format

The importer expects JSON files with this structure:

```json
{
  "metadata": {
    "version": "1.0.0",
    "exporter": "Blender Curve JSON Exporter",
    "blender_version": "4.0.0",
    "curve_count": 2
  },
  "curves": [
    {
      "name": "Curve1",
      "object_type": "CURVE",
      "dimensions": 3,
      "splines": [
        {
          "type": "BEZIER",
          "use_cyclic_u": false,
          "points": [
            {
              "co": [0, 0, 0],
              "handle_left": [-1, 0, 0],
              "handle_right": [1, 0, 0]
            }
          ]
        }
      ]
    }
  ]
}
```

## Features

- **Selective Import**: Import only specific curves by name
- **Automatic Parent Node**: Creates a parent node to organize imported curves
- **Signal Support**: Get notified when import completes or fails
- **Curve3D Resources**: Creates proper Curve3D resources for use in Path3D nodes
- **Cyclic Curve Support**: Handles closed/cyclic curves properly
- **Error Handling**: Comprehensive error checking and reporting

## API Reference

### BlenderCurveImporter

#### Properties
- `json_file_path: String` - Path to the JSON file
- `curves_to_import: Array[String]` - List of curve names to import
- `auto_import_on_ready: bool` - Auto-import when node is ready
- `create_parent_node: bool` - Create a parent node for curves
- `parent_node_name: String` - Name for the parent node

#### Methods
- `import_curves_from_json(file_path: String, curve_names: Array[String] = [])` - Import curves from JSON
- `get_imported_curves() -> Array[Curve3D]` - Get array of imported curves
- `clear_imported_curves()` - Clear all imported curves
- `get_curve_point_count(curve_index: int) -> int` - Get point count for a curve
- `get_curve_length(curve_index: int) -> float` - Get length of a curve

#### Signals
- `import_completed(curve_count: int)` - Emitted when import succeeds
- `import_failed(error_message: String)` - Emitted when import fails

## Examples

### Following a Curve with an Object

```gdscript
# Make an object follow along a curve
func follow_curve(object: Node3D, curve_index: int, speed: float = 1.0):
    var curves = importer.get_imported_curves()
    if curve_index < curves.size():
        var curve = curves[curve_index]
        var tween = create_tween()
        tween.tween_method(
            func(distance): 
                object.global_position = curve.sample_baked(distance)
            , 0.0, curve.get_baked_length(), curve.get_baked_length() / speed
        )
```

### Creating a Path3D from Imported Curve

```gdscript
# Create a visible path from an imported curve
func create_visible_path(curve_index: int):
    var curves = importer.get_imported_curves()
    if curve_index < curves.size():
        var path = Path3D.new()
        path.curve = curves[curve_index]
        add_child(path)
```

## Troubleshooting

### Common Issues

1. **"JSON file not found"**: Make sure the file path is correct and the file exists
2. **"Failed to parse JSON"**: Check that the JSON file is valid and matches the expected format
3. **"Invalid JSON structure"**: Ensure the JSON has the required "metadata" and "curves" fields
4. **No curves imported**: Check that the curve names in `curves_to_import` match the names in the JSON file

### Debug Tips

- Enable debug output to see import progress
- Check the console for error messages
- Verify the JSON file structure matches the expected format
- Use the example script as a starting point

## License

This importer is provided as-is for use with the Blender Curve JSON Exporter addon.
