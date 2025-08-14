# quick_test.py
from backend import generate_reply
from utils import simple_budget

# Sample user profile
sample_profile = {
    "role": "software engineer",
    "monthly_income": 50000,
    "country": "IN",
    "fixed_expenses": {"rent": 15000, "subscriptions": 2000}
}

def test_imports():
    try:
        from backend import generate_reply
        from utils import simple_budget
        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import error: {e}")
        return False

def test_backend():
    try:
        response = generate_reply("test_user", "How can I save money?", sample_profile)
        print(f"✓ Backend working: {response[:80]}...")
        return True
    except Exception as e:
        print(f"✗ Backend error: {e}")
        return False

def test_utils():
    try:
        budget = simple_budget(50000)
        print(f"✓ Utils working: Budget={budget}")
        return True
    except Exception as e:
        print(f"✗ Utils error: {e}")
        return False

def test_sample_chat():
    try:
        messages = [
            "How can I save more money this month?",
            "What investment options should I consider?",
            "How much tax do I have to pay?",
            "I want to manage my debt better."
        ]
        print("✓ Testing chat replies:")
        for i, msg in enumerate(messages, 1):
            reply = generate_reply(user_id=f"user_{i}", message=msg, profile=sample_profile)
            print(f"  Test {i}: {reply[:80]}...")
        return True
    except Exception as e:
        print(f"✗ Sample chat test error: {e}")
        return False

if __name__ == "__main__":
    print("Running quick tests...")
    print("-" * 50)
    tests = [test_imports, test_backend, test_utils, test_sample_chat]
    passed = 0
    for test in tests:
        if test():
            passed += 1
        print()
    print("-" * 50)
    print(f"Tests passed: {passed}/{len(tests)}")
    if passed == len(tests):
        print("🎉 All tests passed! The app should work correctly.")
    else:
        print("⚠ Some tests failed. Check the errors above.")