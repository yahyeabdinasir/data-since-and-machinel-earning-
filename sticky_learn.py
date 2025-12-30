import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

# 1. Generate your data (actual vs predicted labels)
y_true = [0, 1, 0, 1]  # Actual ground truth
y_pred = [1, 1, 0, 1]  # Model predictions

# 2. Compute the confusion matrix
cm = confusion_matrix(y_true, y_pred)

# 3. Create the visual display
disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=['Class 0', 'Class 1'])

# 4. Plot and show
disp.plot(cmap=plt.cm.Blues)
plt.title("Confusion Matrix")
plt.show()
