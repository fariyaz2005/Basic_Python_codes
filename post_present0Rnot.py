post = input("Enter your post : ")

post_lower = post.lower()

count = post_lower.count("fariyaz")

if "fariyaz" in post_lower:
    print("fariyaz is present in post")
    if count > 0:
        print(f"fariyazi it is present {count} times(s).")
else:
    print("fariyaz is not present in post")
    