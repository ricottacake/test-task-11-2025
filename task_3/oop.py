
from abc import ABC, abstractmethod
from typing import Literal
import numpy as np


class DigitClassificationInterface(ABC):
    """
    Abstract base class for digit classification models.
    All models must implement the predict method.
    """
    
    @abstractmethod
    def predict(self, image: np.ndarray) -> int:
        """
        Predict the digit from an image.
        
        Args:
            image: numpy array
            
        Returns:
            int: predicted digit (0-9)
        """
        pass


class CNNClassifier(DigitClassificationInterface):
    """
    Convolutional Neural Network classifier.
    """
    
    def __init__(self):
        pass
        
    def predict(self, image: np.ndarray) -> int:
        """
        Predict digit using CNN model.
        
        Args:
            image: numpy array of shape (28, 28, 1)
            
        Returns:
            int: predicted digit (0-9)
        """
        raise NotImplementedError("CNN model not implemented.")


class RandomForestClassifier(DigitClassificationInterface):
    """
    Random Forest classifier.
    """
    
    def __init__(self):
        pass
        
    def predict(self, image: np.ndarray) -> int:
        """
        Predict digit using Random Forest model.
        
        Args:
            image: numpy array of shape (784, 1)
            
        Returns:
            int: predicted digit (0-9)
        """
        raise NotImplementedError("Random Forest model not implemented.")


class RandomClassifier(DigitClassificationInterface):
    """
    Random classifier that returns random predictions.
    """
    
    def __init__(self):
        pass
        
    def predict(self, image: np.ndarray) -> int:
        """
        Predict digit randomly (0-9).
        
        Args:
            image: numpy array of shape (10, 10, 1)
            
        Returns:
            int: random digit (0-9)
        """
        raise NotImplementedError("Random model not implemented.")


class DigitClassifier:
    """
    Main classifier that provides a unified interface for all algorithms.
    """
    
    def __init__(self, algorithm: Literal["cnn", "rf", "rand"]):
        """
        Initialize the classifier with the specified algorithm.
        
        Args:
            algorithm: str, one of 'cnn', 'rf', 'rand'
        """
        if algorithm not in ['cnn', 'rf', 'rand']:
            raise ValueError(f"Algorithm must be 'cnn', 'rf', or 'rand', got '{algorithm}'")
        
        self.algorithm = algorithm

        if algorithm == 'cnn':
            self.model = CNNClassifier()
        elif algorithm == 'rf':
            self.model = RandomForestClassifier()
        elif algorithm == 'rand':
            self.model = RandomClassifier()
    
    def predict(self, image: np.ndarray) -> int:
        """
        Predict the digit from an image using the selected algorithm.
        
        Args:
            image: numpy array
            
        Returns:
            int: predicted digit (0-9)
        """
        
        return self.model.predict(image)