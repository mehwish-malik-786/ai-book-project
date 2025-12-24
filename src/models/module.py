"""
Module Entity
- **Name**: String (required) - The name of the module (e.g., "ROS 2 Fundamentals")
- **Description**: Text (required) - Detailed description of the module content
- **Learning Objectives**: Array<String> (required) - List of learning objectives for the module
- **Duration**: Number (required) - Duration in weeks
- **Prerequisites**: Array<String> - List of prerequisite modules or knowledge
- **Topics**: Array<String> - List of topics covered in the module
- **Assessment Methods**: Array<String> - Methods to assess student understanding
- **Code Examples**: Array<String> - Links or references to code examples
"""

class Module:
    def __init__(self, name, description, learning_objectives, duration, prerequisites=None, topics=None, assessment_methods=None, code_examples=None):
        self.id = None  # Will be set by the system
        self.name = name
        self.description = description
        self.learning_objectives = learning_objectives
        self.duration = duration
        self.prerequisites = prerequisites or []
        self.topics = topics or []
        self.assessment_methods = assessment_methods or []
        self.code_examples = code_examples or []
        self.created_at = None
        self.updated_at = None

    def __str__(self):
        return f"Module: {self.name}"