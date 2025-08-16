extends Node3D

# Example usage of the BlenderCurveImporter
# Attach this script to a Node3D in your scene

@export var json_file_path: String = "res://curves.json"
@export var curves_to_import: Array[String] = ["Cross Section", "Track Curve"]  # Leave empty to import all
@export var auto_import: bool = true

var curve_importer: BlenderCurveImporter

func _ready():
	if auto_import:
		import_curves()

func import_curves():
	"""Import curves from the JSON file"""
	# Create the importer
	curve_importer = BlenderCurveImporter.new()
	curve_importer.name = "CurveImporter"
	
	# Connect signals
	curve_importer.import_completed.connect(_on_import_completed)
	curve_importer.import_failed.connect(_on_import_failed)
	
	# Add to scene
	add_child(curve_importer)
	
	# Start import
	curve_importer.import_curves_from_json(json_file_path, curves_to_import)

func _on_import_completed(curve_count: int):
	print("✅ Successfully imported " + str(curve_count) + " curves!")
	
	# Example: Access imported curves
	var curves = curve_importer.get_imported_curves()
	for i in range(curves.size()):
		var curve = curves[i]
		print("Curve " + str(i) + ": " + str(curve.get_point_count()) + " points, length: " + str(curve.get_baked_length()))

func _on_import_failed(error_message: String):
	print("❌ Import failed: " + error_message)

# Manual import function (call this from UI or other scripts)
func manual_import(file_path: String, curve_names: Array[String] = []):
	"""Manually trigger curve import"""
	if curve_importer == null:
		curve_importer = BlenderCurveImporter.new()
		curve_importer.name = "CurveImporter"
		curve_importer.import_completed.connect(_on_import_completed)
		curve_importer.import_failed.connect(_on_import_failed)
		add_child(curve_importer)
	
	curve_importer.import_curves_from_json(file_path, curve_names)



# Example: Create a simple UI for curve import
func create_import_ui():
	"""Create a simple UI for importing curves"""
	var button = Button.new()
	button.text = "Import Curves"
	button.pressed.connect(_on_import_button_pressed)
	
	# Add to UI (you'll need to position this appropriately)
	# get_tree().current_scene.add_child(button)

func _on_import_button_pressed():
	"""Handle import button press"""
	manual_import(json_file_path, curves_to_import)

# Example: Follow a curve with an object
func follow_curve_with_object(object: Node3D, curve_index: int, speed: float = 1.0):
	"""Make an object follow along a specific curve"""
	if curve_importer == null:
		print("No curves imported yet!")
		return
	
	var curves = curve_importer.get_imported_curves()
	if curve_index >= curves.size():
		print("Invalid curve index!")
		return
	
	var curve = curves[curve_index]
	var tween = create_tween()
	var curve_length = curve.get_baked_length()
	
	# Create a tween to move along the curve
	tween.tween_method(
		func(distance): 
			var pos = curve.sample_baked(distance)
			object.global_position = pos
		, 0.0, curve_length, curve_length / speed
	)
	tween.set_loops()  # Loop forever

# Example: Get curve information
func print_curve_info():
	"""Print information about all imported curves"""
	if curve_importer == null:
		print("No curves imported yet!")
		return
	
	var curves = curve_importer.get_imported_curves()
	print("=== Curve Information ===")
	for i in range(curves.size()):
		var curve = curves[i]
		print("Curve " + str(i) + ":")
		print("  Points: " + str(curve.get_point_count()))
		print("  Length: " + str(curve.get_baked_length()))
		print("  First point: " + str(curve.get_point_position(0)))
		print("  Last point: " + str(curve.get_point_position(curve.get_point_count() - 1)))
		print("---")
