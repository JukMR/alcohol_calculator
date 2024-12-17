from flask import Flask, request, render_template, jsonify
from alcohol_calculator.calculation_functions import (
    calculate_from_alcohol_grams,
    calculate_from_alcohol_ml,
    calculate_from_water_grams,
    calculate_total_volume,
    calculate_total_volume_in_grams,
)
from alcohol_calculator.converters import AlcoholConverter, WaterConverter
from alcohol_calculator.custom_types import Results

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():
    try:
        # Extract form data
        calculation_type = request.form["calculation_type"]
        value = float(request.form["value"])

        # Perform the relevant calculation
        if calculation_type == "total_volume":
            alcohol_ml, water_ml = calculate_total_volume(final_70_alcohol_in_ml=value)
            alcohol_grams, water_mass = calculate_total_volume_in_grams(final_70_alcohol_in_ml=value)
        elif calculation_type == "total_mass":
            magic_constant = 0.3170731707317073
            water_mass = value * magic_constant
            alcohol_grams = value - water_mass
            water_ml = water_mass
            alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)
        elif calculation_type == "alcohol_mass":
            water_mass = calculate_from_alcohol_grams(alcohol_grams=value)
            water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
            alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=value)
        elif calculation_type == "alcohol_ml":
            water_mass = calculate_from_alcohol_ml(alcohol_ml=value)
            water_ml = WaterConverter.convert_mass_to_volume(mass=water_mass)
            alcohol_grams = AlcoholConverter.convert_volume_to_mass(volume=value)
        elif calculation_type == "water_mass":
            water_mass = value
            alcohol_grams = calculate_from_water_grams(water_grams=value)
            alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)
        else:  # water_ml
            water_mass = value
            alcohol_grams = calculate_from_water_grams(water_grams=value)
            alcohol_ml = AlcoholConverter.convert_mass_to_volume(mass=alcohol_grams)

        # Return results
        result = Results(
            alcohol_ml=alcohol_ml,
            alcohol_grams=alcohol_grams,
            water_ml=water_ml,
            water_mass=water_mass,
        )
        return jsonify({"status": "success", "result": result._asdict()})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
