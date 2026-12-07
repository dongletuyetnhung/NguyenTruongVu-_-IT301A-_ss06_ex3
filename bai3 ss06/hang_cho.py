class RideQueue:

    def __init__(self):
        self._items = []

    def join(self, code):
       
        self._items.append(code)

    def serve(self):
        
        if len(self._items) == 0:
            return None
        first_code = self._items.pop(0)
        return first_code

    def position(self, code):
        
        if code not in self._items:
            return None
        idx = self._items.index(code)
        return idx + 1

    def cancel(self, code):
       
        if code not in self._items:
            return False
        self._items.remove(code)
        return True

    def size(self):
        return len(self._items)


if __name__ == "__main__":
    q = RideQueue()
    for code in ("YC01", "YC02", "YC03", "YC04"):
        q.join(code)
    print("Phục vụ:", q.serve(), q.serve())
    print("Vị trí của YC04:", q.position("YC04"))
    print("Vị trí của YC09:", q.position("YC09"))
    print("Hủy YC03:", q.cancel("YC03"), "| hủy YC09:", q.cancel("YC09"))
    print("Phục vụ:", q.serve(), "| tiếp:", q.serve(), "| còn lại:", q.size())