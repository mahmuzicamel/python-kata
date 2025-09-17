class DictionaryInverter:

    def invert_dict_amel(self, dictionary: dict[str, str]) -> dict[str, list[str]]:
        result = dict()

        for key, value in dictionary.items():
            current_value = result.get(value)

            if current_value is None:
                a_list = [key]
                result[value] = a_list
            else:
                a_list = result[value]
                a_list.append(key)
                result[value] = a_list

        return result

    def invert_dict(self, dictionary: dict[str, str]) -> dict[str, list[str]]:
        result = dict()

        for key, value in dictionary.items():
            result.setdefault(value, []).append(key)

        return result

