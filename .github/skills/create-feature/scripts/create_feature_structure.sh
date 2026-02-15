# Here we will create the folder structure for a new feature, as well as branching from the current or main branch. 
# This script will be called by the create-feature workflow, and it will receive the name of the feature as an argument.
#!/bin/bash

# Check if the feature name is provided
if [ -z "$1" ]; then # -z checks if the string is empty
    echo "Error: No feature name provided."
    echo "Usage: $0 <feature-name>"
    exit 1
fi

FEATURE_NAME=$1
# Create the folder structure for the new feature

mkdir -p "src/features/$FEATURE_NAME"

# Create a new branch for the feature
git checkout -b "feature-$FEATURE_NAME"