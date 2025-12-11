

# Кастомные ошибки. Для тестовой задачи не нужны, но пусть будут.

class PhoneException(Exception):
    def __init__(self, error='Не известная ошибка, обратитесь в тех поддержку',
                 err_code=500, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.error = error
        self.err_code = err_code



class RedisException(PhoneException):
    def __init__(self, error='Ошибка при работе с Redis',
                 err_code=500, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.error = error
        self.err_code = err_code