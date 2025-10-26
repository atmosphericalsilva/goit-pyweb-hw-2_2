from abc import ABC, abstractmethod

class UserView(ABC):
    @abstractmethod
    def show_book(self, book):
        pass

    @abstractmethod
    def show_cmds(self, list):
        pass


class ConsoleView(UserView):
    def show_book(self, book):
        print(book if book else "No contacts")

    def show_cmds(self, cmd_list):
        print(cmd_list)