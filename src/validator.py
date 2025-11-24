# i didnt know what else to put here so i just made this thing
class Validator:

    @staticmethod
    def validate_title(t):
        # just checking it’s not empty
        if isinstance(t, str) and t.strip() != "":
            return True
        return False
