from query.query_layer import QueryLayer

class CLI:
    def __init__(self, query_layer):
        self.ql = query_layer

    def mainloop(self) -> None:
        print(self.ql.print_welcome())

        while True:
            print(self.ql.print_prompt())
            user_input = input("> ").strip()

            if user_input.lower() in ("quit", "exit", "close"):
                break

            if user_input.lower() in ("help", "?"):
                print(self.ql.print_help())
                continue

            answer = self.ql.handle(user_input)
            print(answer)