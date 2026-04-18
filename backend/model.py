from sklearn.tree import DecisionTreeClassifier
import numpy as np

class FocusPredictor:
    def __init__(self):
        self.model = DecisionTreeClassifier(max_depth=4)
        self.is_trained = False
        self._train_model()
        
    def _train_model(self):
        """
        Train a small static dataset on initialization.
        Features: 
          - difficulty: 1 (Easy), 2 (Medium), 3 (Hard)
          - past_score: 0 - 100
        Output:
          - focus_level: 0 (Low), 1 (Medium), 2 (High)
        """
        # Feature Matrix X (difficulty, past_score)
        X = np.array([
            [1, 90], [1, 80], [1, 60], [1, 40],
            [2, 90], [2, 70], [2, 45], [2, 30],
            [3, 85], [3, 60], [3, 30], [3, 10]
        ])
        
        # Target y (lower score or higher difficulty -> higher focus needed)
        y = np.array([
            0, 0, 1, 1, # Easy
            0, 1, 2, 2, # Medium
            1, 2, 2, 2  # Hard
        ])
        
        self.model.fit(X, y)
        self.is_trained = True
        
    def predict_focus(self, difficulty, past_score):
        """
        Predicts focus level (Low, Medium, High).
        difficulty: 1 (Easy), 2 (Medium), 3 (Hard)
        past_score: 0-100
        """
        if not self.is_trained:
            self._train_model()
            
        prediction = self.model.predict([[difficulty, past_score]])[0]
        mapping = {0: "Low", 1: "Medium", 2: "High"}
        return mapping[prediction]

# Instantiate a global predictor
focus_predictor = FocusPredictor()

def predict_focus_level(difficulty, past_score=50):
    """
    Helper to access the predictive model.
    Default past_score is 50 if none provided to generalize.
    """
    return focus_predictor.predict_focus(difficulty, past_score)
