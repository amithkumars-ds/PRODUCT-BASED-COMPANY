import math
import numpy as np


class NeuralNetwork:
    def __init__(
        self, input_size: int, hidden_size: int, output_size: int, seed: int = 42
    ) -> None:
        self.input_size = input_size
        self.hidden_size = hidden_size
        self.output_size = output_size
        self.rng = np.random.default_rng(seed=seed)

        # input -> hidden
        self.W1 = self.rng.standard_normal((input_size, hidden_size))
        self.b1 = np.zeros((1, hidden_size))

        # hidden -> output
        self.W2 = self.rng.standard_normal((hidden_size, output_size))
        self.b2 = np.zeros((1, output_size))

    def sigmoid(self, z):
        return 1 / (1 + np.exp(-z))

    def sigmoid_derivative(self, z):
        s = self.sigmoid(z)
        return s * (1 - s)

    def forward(self, X):
        # input -> hidden (h = activation(X@W1 + b1))
        self.Z1 = X @ self.W1 + self.b1
        self.H = self.sigmoid(self.Z1)

        # hidden -> output (Y_hat = activation(H@W2 + b2))
        self.Z2 = self.H @ self.W2 + self.b2
        self.Y_pred = self.sigmoid(self.Z2)

        return self.Y_pred

    def calculate_loss(self, y_true, y_pred):
        if y_true.shape != y_pred.shape:
            raise ValueError("Shape mismatch")
        if len(y_true) != len(y_pred):
            raise ValueError(
                f"Length mismatch! y_true: {len(y_true)}, y_pred: {y_pred}"
            )
        if y_true.size == 0:
            raise ValueError("Empty input array: y_true")
        if y_pred.size == 0:
            raise ValueError("Empty input array: y_pred")

        m = len(y_true)
        errors = y_pred - y_true
        loss = (0.5 / m) * (errors.T) @ errors

        return loss[0][0]

    def backward(self, X, y_true):
        m = X.shape[0]

        # output layer gradient
        self.delta2 = ((self.Y_pred - y_true) * self.sigmoid_derivative(self.Z2)) / m

        self.dW2 = self.H.T @ self.delta2
        self.db2 = np.sum(self.delta2, axis=0, keepdims=True)

        self.delta1 = (self.delta2 @ self.W2.T) * self.sigmoid_derivative(self.Z1)

        self.dW1 = X.T @ self.delta1
        self.db1 = np.sum(self.delta1, axis=0, keepdims=True)

    def update_weights(self, learning_rate):
        self.W1 -= learning_rate * self.dW1
        self.b1 -= learning_rate * self.db1

        self.W2 -= learning_rate * self.dW2
        self.b2 -= learning_rate * self.db2

    def train(self, X, y, epochs, learning_rate):
        for epoch in range(epochs):
            # 1. forward propagation
            y_pred = self.forward(X)

            # 2. calculate loss
            loss = self.calculate_loss(y, y_pred)

            # 3. back propagation
            self.backward(X, y)

            # 4. update weights
            self.update_weights(learning_rate)

            # 5. Print loss every 100 epochs
            if epoch % 100 == 0:
                print(f"Epoch {epoch}, Loss: {loss:.6f}")

    def predict(self, X):
        probabilities = self.forward(X)
        predictions = (probabilities >= 0.5).astype(int)

        return predictions


if __name__ == "__main__":
    from sklearn.metrics import (
        accuracy_score,
        precision_score,
        recall_score,
        f1_score,
        confusion_matrix,
        classification_report,
    )

    # 1. Generate dataset

    rng = np.random.default_rng(42)

    samples_per_cluster = 125
    noise = 0.35

    centers = [(-1, -1, 1), (1, 1, 1), (-1, 1, 0), (1, -1, 0)]

    X_parts = []
    y_parts = []

    for x1, x2, label in centers:
        points = rng.normal(loc=[x1, x2], scale=noise, size=(samples_per_cluster, 2))

        X_parts.append(points)
        y_parts.append(np.full((samples_per_cluster, 1), label))

    X = np.vstack(X_parts)
    y = np.vstack(y_parts)

    # 2. Shuffle dataset

    indices = rng.permutation(len(X))

    X = X[indices]
    y = y[indices]

    # 3. Train-test split (80:20)

    split_index = int(0.8 * len(X))

    X_train = X[:split_index]
    X_test = X[split_index:]

    y_train = y[:split_index]
    y_test = y[split_index:]

    # 4. Feature scaling

    mean = X_train.mean(axis=0)
    std = X_train.std(axis=0)

    X_train = (X_train - mean) / std
    X_test = (X_test - mean) / std

    # 5. Initialize neural network

    model = NeuralNetwork(input_size=2, hidden_size=8, output_size=1)

    # 6. Train

    model.train(X_train, y_train, epochs=5000, learning_rate=0.5)

    # 7. Predictions

    y_pred = model.predict(X_test)

    # 8. Evaluation

    print("\n--- Evaluation Results ---")

    print("Accuracy:", accuracy_score(y_test, y_pred))

    print("Precision:", precision_score(y_test, y_pred, zero_division=0))

    print("Recall:", recall_score(y_test, y_pred, zero_division=0))

    print("F1 Score:", f1_score(y_test, y_pred, zero_division=0))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))
