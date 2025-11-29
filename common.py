
class DFAV1:
    """
    >>> dfa = DFAV1()
    >>> dfa.insert("sexy")
    >>> hit_words = dfa.match("hello sexy baby")
    >>> print hit_words
    >>> ["sexy"]
    """

    def __init__(self):
        self.root = {}
        self.end_flag = "\x00"

    def insert(self, word):
        if not isinstance(word, str):
            word = word.decode("utf-8")
        word = word.lower().strip()
        node = self.root
        for c in word:
            if c not in node:
                node[c] = {}
            node = node[c]
        else:
            # 词尾标志
            node[self.end_flag] = True

    # def remove(self, word):
    #     if not isinstance(word, str):
    #         word = word.decode("utf-8")
    #     word = word.lower().strip()

    #     dict_stack = [("ok", self.root)]
    #     for c in word:
    #         _, char_to_dict = dict_stack[-1]
    #         dict_stack.append((c, char_to_dict[c]))

    #     c, top_node = dict_stack[-1]
    #     if top_node.get(self.end_flag) is not True:
    #         # print(f"{word} not found.")
    #         return False, f"{word} not found."

    #     origin_stack_length = len(dict_stack)

    #     while c != "ok":
    #         c, top_node = dict_stack[-1]

    #         if (
    #             top_node.get(self.end_flag) is True
    #             and len(top_node) > 1
    #             and len(dict_stack) == origin_stack_length
    #         ):
    #             top_node.pop(self.end_flag)
    #             break

    #         if (
    #             top_node.get(self.end_flag) is True
    #             and len(top_node) == 1
    #             and len(dict_stack) == origin_stack_length
    #             or len(top_node) == 0
    #         ):
    #             drop_c = c
    #             dict_stack = dict_stack[:-1]
    #             c, top_node = dict_stack[-1]
    #             top_node.pop(drop_c)

    #         if len(top_node) > 0 and len(dict_stack) < origin_stack_length:
    #             break

    #     return True, ""

    def _search(self, text):
        """
        返回从trie树中匹配到的词语列表
        :param text:
        :return: hit_words: ["word1", "word2"]
        """
        node = self.root
        hit_chars = []
        hit_words = []
        for c in text:
            hit_chars.append(c)
            node = node.get(c.lower())
            if not node:
                """ 没有下一个相匹配的字符，查找中断 """
                break
            if node.get(self.end_flag, False):
                """ 匹配到词尾标志，保存当前词语继续向前查找 """
                hit_words.append("".join(hit_chars))
        return hit_words

    def match(self, text):
        """
        为传入的文本从trie树中查找匹配到的词语
        :param text: 待匹配文本
        :return: 匹配到的词语列表
        """
        if not isinstance(text, str):
            text = text.decode("utf-8")
        hit_words = set()
        start = 0
        while start < len(text):
            words = self._search(text[start:])
            valid_words = self._check_complete_word(start, words, text)
            hit_words.update(valid_words)
            start += 1

        return hit_words

    @staticmethod
    def _check_complete_word(start, words, text):
        """
        判断当前搜索到的子串是不是一个完整词语
        1、子串开头是否处于整个文本开始位置，或者字串开头的前一个位置为非（字母、数字）等
        2、子串结尾是否处于整个文本的结尾位置，或者子串结尾的后一个位置为非（字母、数字）等
        :param start: 词语在文本中的开始位置
        :param words: 待验证的词语列表
        :param text: 完整文本
        :return:
        """
        valid_words = []
        for word in words:
            if word and (
                (start == 0 or not text[start - 1].isalnum())
                and (
                    start + len(word) >= len(text)
                    or not text[start + len(word)].isalnum()
                )
            ):
                valid_words.append(word)
        return valid_words

class DFAV2:
    pass