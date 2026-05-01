import pandas as pd
import matplotlib.pyplot as plt

def prompt_ai_solution(error_message):
    """Simulates sending the error to an LLM for analysis."""
    if "timeout" in error_message:
        return "AI Suggestion: Check controller firmware routing or increase write delay buffer."
    elif "Thermal" in error_message:
        return "AI Suggestion: Verify heatsink seating and ambient test chamber temperature."
    else:
        return "AI Suggestion: Run standard diagnostic suite."


print("---LOG ANALYSIS INITIATED---")

# List for error storage
errors_found = []

# Open, read, close test data. I/O.
with open("test_data.log", "r") as file:
    for line in file:
        # Check if substring "ERROR" is in the string line
        if "ERROR" in line:
            # If so, clean formatting and add to list
            clean_line = line.strip()
            errors_found.append(clean_line)

print(f"Total errors found: {len(errors_found)}")

# Process errors with AI
print("\n---AI ANALYSIS---")

# Convert list to a set, removes dupe errors
unique_errors = set(errors_found)

for error in unique_errors:
    # Call function and store returned string in 'fix'
    fix = prompt_ai_solution(error)
    print(f"Issue: [{error}]")
    print(f"Fix: {fix}\n")

print("---ANALYSIS COMPLETE---")

# Data Visualization
print("\n---GENERATING ERROR REPORT CHART---")

# Convert original list into a Pandas DataFrame
error_dataframe = pd.DataFrame(errors_found, columns=["Error Type"])

# Count how many times each error occurred
error_counts = error_dataframe["Error Type"].value_counts()

# Config the Matplotlib bar chart
error_counts.plot(kind="bar", color="darkred", figsize=(8, 5))
plt.title("Hardware Test Error Frequency")
plt.xlabel("Error Type")
plt.ylabel("Number of Occurrences")
plt.xticks(rotation=15)   
plt.tight_layout()        

# Render window
plt.show()