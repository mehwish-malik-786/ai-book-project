# Data Model: AI Robotics Modules

## Module Entity
- **Name**: String (required) - The name of the module (e.g., "ROS 2 Fundamentals")
- **Description**: Text (required) - Detailed description of the module content
- **Learning Objectives**: Array<String> (required) - List of learning objectives for the module
- **Duration**: Number (required) - Duration in weeks
- **Prerequisites**: Array<String> - List of prerequisite modules or knowledge
- **Topics**: Array<String> - List of topics covered in the module
- **Assessment Methods**: Array<String> - Methods to assess student understanding
- **Code Examples**: Array<String> - Links or references to code examples

## Exercise Entity
- **Title**: String (required) - Title of the exercise
- **Description**: Text (required) - Detailed description of the exercise
- **Module**: String (required) - The module this exercise belongs to
- **Difficulty Level**: Enum (required) - Beginner, Intermediate, Advanced
- **Estimated Time**: Number (required) - Time in hours to complete the exercise
- **Instructions**: Text (required) - Step-by-step instructions for the exercise
- **Expected Output**: Text (required) - What the student should achieve
- **Resources**: Array<String> - Links to required resources or tools

## Assessment Entity
- **Title**: String (required) - Title of the assessment
- **Module**: String (required) - The module this assessment belongs to
- **Type**: Enum (required) - Quiz, Practical, Project, Presentation
- **Weight**: Number (required) - Weight of the assessment in final grade (0-100%)
- **Questions**: Array<Object> - Array of questions with text and answer options
- **Passing Score**: Number (required) - Minimum score required to pass (0-100%)
- **Time Limit**: Number - Time limit in minutes (null if untimed)

## Capstone Project Entity
- **Title**: String (required) - Title of the capstone project
- **Description**: Text (required) - Detailed description of the project
- **Learning Outcomes**: Array<String> (required) - Learning outcomes to be demonstrated
- **Requirements**: Array<String> (required) - Technical requirements for the project
- **Evaluation Criteria**: Array<String> (required) - Criteria for evaluation
- **Timeline**: Object (required) - Start and end dates for the project
- **Resources**: Array<String> - Links to required resources or tools
- **Deliverables**: Array<String> - List of required deliverables

## Student Progress Entity
- **Student ID**: String (required) - Unique identifier for the student
- **Module**: String (required) - The module being tracked
- **Completion Status**: Enum (required) - Not Started, In Progress, Completed
- **Score**: Number - Score achieved (0-100)
- **Completion Date**: Date - Date when the module was completed
- **Feedback**: Text - Feedback from the instructor
- **Assessment Results**: Array<Object> - Results of assessments within the module

## Key Relationships:
- Module contains multiple Exercises
- Module has one or more Assessments
- Module may have Prerequisites (other Modules)
- Capstone Project integrates multiple Modules
- Student Progress tracks progress across Modules