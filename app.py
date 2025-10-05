from flask import Flask, render_template, request, jsonify
# Import the functions from our other file
from prompt_perfector import configure_api, generate_perfect_prompt, get_final_response

# Initialize the Flask application
app = Flask(__name__)

# Configure the API once when the app starts
try:
    configure_api()
except ValueError as e:
    print(f"API CONFIGURATION ERROR: {e}")
    # In a real app, you might want to handle this more gracefully.
    # For now, we print the error and continue.


@app.route('/')
def index():
    """
    This function's ONLY job is to serve the main HTML page.
    It runs when someone first visits the site.
    """
    return render_template('index.html')


@app.route('/process', methods=['POST'])
def process():
    """
    This is our API endpoint. It handles processing the data
    and returns the results as JSON, which the JavaScript in index.html expects.
    """
    try:
        # Get the data from the incoming JavaScript request
        data = request.get_json()
        user_input = data.get('user_input', '')
        output_format = data.get('output_format', '')
        goal_or_audience = data.get('goal_or_audience', '')

        # Call the imported functions from our logic module
        perfected_prompt = generate_perfect_prompt(
            user_input, output_format, goal_or_audience)

        # Check if the first call returned an error string from the logic module
        if perfected_prompt is None or perfected_prompt.startswith("Error:"):
            raise Exception(
                perfected_prompt or "Failed to generate perfected prompt.")

        final_answer = get_final_response(perfected_prompt)

        # Check if the second call returned an error string
        if final_answer is None or final_answer.startswith("Error:"):
            raise Exception(final_answer or "Failed to generate final answer.")

        # Return the successful results in JSON format
        return jsonify({
            'success': True,
            'perfected_prompt': perfected_prompt,
            'final_answer': final_answer
        })

    except Exception as e:
        # If any error occurs in the process, return a JSON error message
        print(f"An error occurred in /process: {e}")
        return jsonify({'success': False, 'error': str(e)}), 500


# This allows the script to be run directly
if __name__ == '__main__':
    app.run(debug=True)
