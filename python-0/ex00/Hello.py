ft_list = ["Hello"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

ft_list.append("World!")
ft_tuple = ft_tuple[:1] + ("Belgium!",)
ft_set.remove("tutu!")
ft_set.add("Brussels!")
ft_dict["Hello"] = "42Belgium!"

print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
