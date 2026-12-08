# Placeholder for project hooks
def trainee_feature():
    """
        Implements the trainee feature functionality.
    """
    return {
        "status": "success",
        "message": "Trainee feature implemented"
    }
# Project hooks

def validate_trainee_name(name):
    """Validate that the trainee name is not empty."""
    return bool(name and name.strip())
