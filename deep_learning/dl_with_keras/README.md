### 0. Build Model using Sequential
Write a function build_model(input_dim, neuros_h) to create a shallow neural network with a single hidden layer to perform multi-class classification using the Sequential class
### 1. Build Model using another alternative
Write a function build_model(input_dim, neurons_h) to create a shallow neural network with a single hidden layer to perform multi-class classification, without using the Sequential class
### 2. Compile Model
Write a function compile_model(model, learning_rate=0.01) to configure the keras model for training having
### 3. Train Model
Write a function train_model(model, X, Y, epochs, verbose=1) that trains a Keras model
### 4. Evaluate Model
Write a function evaluate_model(model, X, Y, verbose=0) to assess a trained Keras model's performance on a given data
### 5. Save and Load Model
Write two functions, save_model(model, filepath) and load_model(filepath), to save and reload a Keras model, including its architecture, weights, and optimizer state
### 6. Save and Load Model Weights
Write two functions, save_model_weights(model, filepath) and load_model_weights(model, filepath), to save and reload only the weights of a trained Keras model
### 7. Generate Predictions
Write a function predict(model, X, verbose=0) to make predictions on a given dataset using a trained Keras model
### 8. Build a Deep Neural Network
Write a function build_deep_model(input_dim, hidden_layers) to create a deep neural network to perform multi-class classification
### 9. Getting started with TensorBoard
Write a function log_to_tensorboard(log_dir, model, X, Y, epochs, verbose=1) to log a Keras model’s training metrics to TensorBoard