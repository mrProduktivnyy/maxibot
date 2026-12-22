class BaseMiddleware:
    """
        Базовый класс для middleware.
        Ваши middleware должны наследоваться от этого класса.

        Установите update_sensitive=True, если вы хотите получать различные обновления в
        разных функциях. Например, если вы хотите обрабатывать pre_process для
        обновления message, то вам нужно создать функцию pre_process_message, и
        так далее. То же самое относится к post_process.

        . замечание::
            Если вы хотите использовать middleware, вы должны установить use_class_middlewares=True в вашем
    экземпляре TeleBot.


        .. пример использования:
            class MyMiddleware(BaseMiddleware):
                def __init__(self):
                    self.update_sensitive = True
                    self.update_types = ['message', 'edited_message']

                def pre_process_message(self, message, data):
                    # здесь только обновление message
                    pass

                def post_process_message(self, message, data, exception):
                    pass #  здесь только обновление message для post_process

                def pre_process_edited_message(self, message, data):
                    #  здесь только обновление edited_message
                    pass

                def post_process_edited_message(self, message, data, exception):
                    pass # здесь только обновление edited_message для post_process
    """

    update_sensitive: bool = False

    def __init__(self):
        pass

    def pre_process(self, message, data):
        raise NotImplementedError

    def post_process(self, message, data, exception):
        raise NotImplementedError


class SkipHandler(Exception):
    """
    Класс для пропуска обработчиков.
    Просто верните экземпляр этого класса
    в middleware, чтобы пропустить обработчик.
    Обновление перейдёт к post_process,
    но выполнение обработчика будет пропущено.
    """

    def __init__(self) -> None:
        pass


class CancelUpdate(Exception):
    """
    Класс для отмены обновлений.
    Просто верните экземпляр этого класса
    в middleware, чтобы пропустить обновление.
    Обновление пропустит обработчик и выполнение
    post_process в middleware.
    """

    def __init__(self) -> None:
        pass


class ContinueHandling(Exception):
    """
    Класс для продолжения обработки обновлений в хендлерах.
    Просто верните экземпляр этого класса в хендлерах,
    чтобы продолжить обработку.

    .. пример:

        @bot.message_handler(commands=['start'])
        def start(message):
            bot.send_message(message.chat.id, 'Hello World!')
            return ContinueHandling()

        @bot.message_handler(commands=['start'])
        def start2(message):
            bot.send_message(message.chat.id, 'Hello World2!')

    """

    def __init__(self) -> None:
        pass
