"""
Exercise Entity
- **Title**: String (required) - Title of the exercise
- **Description**: Text (required) - Detailed description of the exercise
- **Module**: String (required) - The module this exercise belongs to
- **Difficulty Level**: Enum (required) - Beginner, Intermediate, Advanced
- **Estimated Time**: Number (required) - Time in hours to complete the exercise
- **Instructions**: Text (required) - Step-by-step instructions for the exercise
- **Expected Output**: Text (required) - What the student should achieve
- **Resources**: Array<String> - Links to required resources or tools
"""

from enum import Enum

class DifficultyLevel(Enum):
    BEGINNER = "Beginner"
    INTERMEDIATE = "Intermediate"
    ADVANCED = "Advanced"

class Exercise:
    def __init__(self, title, description, module, difficulty_level, estimated_time, instructions, expected_output, resources=None):
        self.id = None  # Will be set by the system
        self.title = title
        self.description = description
        self.module = module
        self.difficulty_level = difficulty_level
        self.estimated_time = estimated_time
        self.instructions = instructions
        self.expected_output = expected_output
        self.resources = resources or []
        self.created_at = None
        self.updated_at = None

    def __str__(self):
        return f"Exercise: {self.title} for Module: {self.module}"