#!/usr/bin/env python3
"""
Test script to verify backend functionality with Hugging Face API
"""

def test_backend_import():
    try:
        from backend import generate_reply
        print("✓ Backend imported successfully")
        return True
    except Exception as e:
        print(f"✗ Backend import failed: {e}")
        return False

def test_generate_reply():
    try:
        from backend import generate_reply
        reply = generate_reply("test_user", "Hello, how are you?")
        print(f"✓ Generate reply test passed. Response: {reply[:100]}...")
        return True
    except Exception as e:
        print(f"✗ Generate reply test failed: {e}")
        return False

if __name__ == "__main__":
    print("Testing backend functionality...")
    print("-" * 40)
    
    import_success = test_backend_import()
    if import_success:
        test_generate_reply()
    
    print("-" * 40)
    print("Test completed!") 