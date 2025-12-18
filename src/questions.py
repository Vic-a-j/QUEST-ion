import random


class Questions:
    def __init__(self, q_set):
        self.idx = 0

        if q_set == "DS":
            self.questions = {
                1: "Does a stack Follow FIFO or LIFO?",
                2: "Does a queue follow FIFO or LIFO",
                3: "What data structure uses key-value pairs?",
                4: "What data structure stores unique elements?",
                5: "What data structure is used to store a sequence of elements and is represented as []?",
                6: "What data structure is used to store elements in a hierarchy?",
                7: "What type of tree has an array of elements per node?",
                8: "What type of tree where a node only has only 2 children at most?",
                9: "Does python's array implementation have dynamic size? True or False",
                10: "Does java's array implementation have dynamic size? True or False",
                11: "Which data structure stores a collection of elements in a sorted manner with O(log n) search time?",
                12: "What data structure has a head, with a field called next?",
                13: "What data structure is described as a 'circular list'",
                14: "A binary search tree guarantees O(1) search, insert, and delete operations. True or False?",
                15: "A set can contain duplicates. True or False?",
                16: "You can search an array in O(1) time for a specific element. True or False?",
                17: "Is a HashMap a Dictionary? True or False?",
                18: "A dictionary requires a unique key, in most languages? True or False?",
                19: "Each node in a binary tree only has up to two nodes? True or False",
                20: "A dictionary has O(1) search time?"
            }

            self.answers = {
                1: "LIFO",
                2: "FIFO",
                3: "Dictionary",
                4: "Set",
                5: "Array",
                6: "Tree",
                7: "B-Tree",
                8: "Binary Tree",
                9: "True",
                10: "False",
                11: "Binary Search Tree",
                12: "Linked List",
                13: "Circular Buffer",
                14: "False",
                15: "False",
                16: "False",
                17: "True",
                18: "True",
                19: "True",
                20: "True"

            }
        elif q_set == "SVV":
            self.questions = {
                1: "Requirements ____ collects requirements from the customers/clients/users",
                2: "Requirements ____ defines the document requirements in an organized and precise manner",
                3: "Requirements _____ verifies that the requirements are correct, complete, and consistent",
                4: "Do inspectors inspect requirements? True or False",
                5: "Does the customer participate in inspection? True or False",
                6: "Is equivalence testing black box testing? True or False",
                7: "In most scenarios, is exhaustive testing feasible? True or False",
                8: "________ _____ are an excellent tool to capture certain kinds of system requirements and to "
                   "document internal system design.",
                9: "________ _______ tests all pairs of variables when combinations to test is very large",
                10: "__________ ______ two-dimensional array of numbers",
                11: "__________ _______ done between unit testing and system testing",
                12: "___ ____ integration is a non-incremental strategy",
                13: "___ ____ is an incremental integration strategy that starts at the highest level",
                14: "______ __ is an incremental integration strategy that starts at the lowest level",
                15: "_______ integration combines both bottom up and top down approaches",
                16: "____ _____ integration is based on criticality.",
                17: "_____ ____ testing uses representation with finite state machines",
                18: "_____ ______ is an automatic verification technique for finite state concurrent systems",
                19: "A _______ is a condition that occurs when two or more processes negate each other",
                20: "A ________ is a condition that occurs when two processes are waiting for the other to complete "
                    "and cannot proceed."
            }

            self.answers = {
                1: "Elicitation",
                2: "Specification",
                3: "Verification",
                4: "True",
                5: "False",
                6: "True",
                7: "False",
                8: "Decision Tables",
                9: "Pairwise Testing",
                10: "Orthogonal Arrays",
                11: "Integration Testing",
                12: "Big Bang",
                13: "Top Down",
                14: "Bottom Up",
                15: "Sandwich",
                16: "Risk Driven",
                17: "State Based",
                18: "Model Checking",
                19: "Livelock",
                20: "Deadlock"
            }
        else:
            self.questions = {
                1: "__ _______ uniquely identifies every device on the internet",
                2: "A ____ is a number assigned to identify a specific service",
                3: "____ protocol is used to load webpages.",
                4: "___ is a connection-oriented protocol",
                5: "___ is a connectionless protocol",
                6: "____ is a common TCP protocol used for sending and receiving email"
            }

            self.answers = {
                1: "IP Address",
                2: "Port",
                3: "HTTP",
                4: "TCP",
                5: "UDP",
                6: "SMTP"
            }

    def genarateQuestion(self):
        randQ = random.randint(1, len(self.questions))
        self.idx = randQ
        return self.questions.get(randQ)

    def getAnswer(self):
        return self.answers.get(self.idx)

    def validateAnswer(self, ans):
        return self.answers.get(self.idx).lower() == ans.lower()
