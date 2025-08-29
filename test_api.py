import requests
import json

# Test cases from the question paper
test_cases = [
    {
        "name": "Example A",
        "data": ["a", "1", "334", "4", "R", "$"]
    },
    {
        "name": "Example B", 
        "data": ["2", "a", "y", "4", "&", "-", "*", "5", "92", "b"]
    },
    {
        "name": "Example C",
        "data": ["A", "ABcD", "DOE"]
    }
]

def test_api(base_url="http://localhost:5000"):
    """
    Test the API with all example cases
    """
    print(f"Testing API at: {base_url}")
    print("=" * 50)
    
    for test_case in test_cases:
        print(f"\n{test_case['name']}:")
        print(f"Input: {test_case['data']}")
        
        try:
            response = requests.post(
                f"{base_url}/bfhl",
                json={"data": test_case['data']},
                headers={"Content-Type": "application/json"}
            )
            
            print(f"Status Code: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print("Response:")
                print(json.dumps(result, indent=2))
            else:
                print(f"Error: {response.text}")
                
        except requests.exceptions.ConnectionError:
            print("Error: Could not connect to the API. Make sure it's running.")
        except Exception as e:
            print(f"Error: {str(e)}")
        
        print("-" * 30)

if __name__ == "__main__":
    # Test locally first
    test_api("http://localhost:5000")
    
    # Uncomment to test deployed version
    # test_api("https://your-deployment-url.vercel.app")
    