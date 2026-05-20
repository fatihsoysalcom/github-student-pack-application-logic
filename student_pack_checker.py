import sys

def check_student_eligibility(is_enrolled, has_github_account, has_valid_id):
    """Checks if a student is eligible for the GitHub Student Developer Pack based on provided criteria."""
    if not is_enrolled:
        return False, "Student must be currently enrolled in an educational institution."
    if not has_github_account:
        return False, "Student must have a GitHub account."
    if not has_valid_id:
        return False, "Student must provide a valid student ID or proof of enrollment."
    
    # Additional checks could be added here, e.g., academic standing, project portfolio.
    # For this example, we'll assume these are the primary requirements.
    
    return True, "Congratulations! You meet the basic eligibility criteria for the GitHub Student Developer Pack."

if __name__ == "__main__":
    print("--- GitHub Student Developer Pack Eligibility Checker ---")
    
    # Simulate user input for demonstration purposes
    # In a real application, you would get this from user input or a form
    student_is_enrolled = True
    student_has_github = True
    student_has_valid_id = True
    
    print(f"Is enrolled: {student_is_enrolled}")
    print(f"Has GitHub account: {student_has_github}")
    print(f"Has valid ID: {student_has_valid_id}")
    print("\nChecking eligibility...")
    
    is_eligible, message = check_student_eligibility(student_is_enrolled, student_has_github, student_has_valid_id)
    
    if is_eligible:
        print(f"\nSuccess: {message}")
    else:
        print(f"\nRejection: {message}")
        sys.exit(1) # Exit with an error code if not eligible
