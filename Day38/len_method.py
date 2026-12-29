#using __len__()
class course():
    def __init__(self,course_name,topics):
        self.couse_name=course_name
        self.topics=topics
    def __len__(self):
        return len(self.topics)
c1=course("python",["functions","loops","opp","variables"])
print(len(c1))