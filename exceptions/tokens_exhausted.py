class TokensExhaustedException(Exception):

    def __str__(self):
        return f"TokensExhaustedError: The model exceed the maximum number of tokens."