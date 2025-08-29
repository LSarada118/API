from flask import Flask, request, jsonify
import re
from datetime import datetime

app = Flask(__name__)

# Replace these with your actual details
USER_DETAILS = {
    "full_name": "Sarada",  # Replace with your actual name in lowercase
    "birth_date": "11082005",  # Replace with your birth date in ddmmyyyy format
    "email": "lakshmisarada0805@gmail.com",  # Replace with your actual email
    "roll_number": "22BCE8356"  # Replace with your actual college roll number
}

def process_data(data_array):
    """
    Process the input array and categorize elements
    """
    try:
        odd_numbers = []
        even_numbers = []
        alphabets = []
        special_characters = []
        numbers_sum = 0
        all_alphabets_for_concat = []
        
        for item in data_array:
            item_str = str(item)
            
            # Check if item is a number
            if item_str.isdigit():
                num = int(item_str)
                if num % 2 == 0:
                    even_numbers.append(item_str)
                else:
                    odd_numbers.append(item_str)
                numbers_sum += num
            
            # Check if item contains only alphabets
            elif item_str.isalpha():
                alphabets.append(item_str.upper())
                # Add each character for concatenation
                for char in item_str:
                    all_alphabets_for_concat.append(char.lower())
            
            # Check for mixed alphanumeric or special characters
            else:
                # Extract alphabets from mixed strings
                alpha_chars = re.findall(r'[a-zA-Z]', item_str)
                if alpha_chars:
                    alphabets.append(item_str.upper())
                    for char in alpha_chars:
                        all_alphabets_for_concat.append(char.lower())
                
                # Extract special characters
                special_chars = re.findall(r'[^a-zA-Z0-9]', item_str)
                for char in special_chars:
                    special_characters.append(char)
                
                # If it's not purely alphabetic and contains special chars, add to special
                if not item_str.isalpha() and special_chars:
                    if not alpha_chars and not item_str.isdigit():
                        special_characters.append(item_str)
        
        # Create concatenation string with alternating caps in reverse order
        concat_string = create_concat_string(all_alphabets_for_concat)
        
        return {
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": list(set(special_characters)),  # Remove duplicates
            "sum": str(numbers_sum),
            "concat_string": concat_string
        }
    
    except Exception as e:
        raise Exception(f"Error processing data: {str(e)}")

def create_concat_string(alphabets_list):
    """
    Create concatenation string in reverse order with alternating caps
    """
    if not alphabets_list:
        return ""
    
    # Reverse the list
    reversed_alphabets = alphabets_list[::-1]
    
    # Apply alternating caps (starting with lowercase)
    result = ""
    for i, char in enumerate(reversed_alphabets):
        if i % 2 == 0:  # Even index - lowercase
            result += char.lower()
        else:  # Odd index - uppercase
            result += char.upper()
    
    return result

@app.route('/bfhl', methods=['POST'])
def process_bfhl():
    """
    Main API endpoint to process the data array
    """
    try:
        # Validate request
        if not request.is_json:
            return jsonify({
                "is_success": False,
                "error": "Request must be JSON"
            }), 400
        
        request_data = request.get_json()
        
        # Validate required fields
        if 'data' not in request_data:
            return jsonify({
                "is_success": False,
                "error": "Missing 'data' field in request"
            }), 400
        
        data_array = request_data['data']
        
        if not isinstance(data_array, list):
            return jsonify({
                "is_success": False,
                "error": "'data' must be an array"
            }), 400
        
        # Process the data
        processed_data = process_data(data_array)
        
        # Create response
        response = {
            "is_success": True,
            "user_id": f"{USER_DETAILS['full_name']}_{USER_DETAILS['birth_date']}",
            "email": USER_DETAILS['email'],
            "roll_number": USER_DETAILS['roll_number'],
            "odd_numbers": processed_data['odd_numbers'],
            "even_numbers": processed_data['even_numbers'],
            "alphabets": processed_data['alphabets'],
            "special_characters": processed_data['special_characters'],
            "sum": processed_data['sum'],
            "concat_string": processed_data['concat_string']
        }
        
        return jsonify(response), 200
    
    except Exception as e:
        return jsonify({
            "is_success": False,
            "error": f"Internal server error: {str(e)}"
        }), 500

@app.route('/bfhl', methods=['GET'])
def get_bfhl():
    """
    GET endpoint to check API status
    """
    return jsonify({
        "operation_code": 1,
        "message": "API is working correctly"
    }), 200

@app.route('/', methods=['GET'])
def health_check():
    """
    Health check endpoint
    """
    return jsonify({
        "status": "API is running",
        "endpoints": ["/bfhl (POST, GET)"]
    }), 200

@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "is_success": False,
        "error": "Endpoint not found"
    }), 404

@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "is_success": False,
        "error": "Method not allowed"
    }), 405

# For Vercel deployment - create handler
def handler(request):
    return app(request.environ, lambda status, headers: None)

if __name__ == '__main__':
    # For development
    app.run(debug=True, host='0.0.0.0', port=5000)