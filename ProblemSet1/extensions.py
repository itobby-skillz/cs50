filename = input("File name: ")

splits = filename.strip().lower().split('.')
extension = splits[len(splits) - 1]
match extension:
    case "gif" | "png":
        print(f"image/{extension}")
    case "jpg" | "jpeg":
        print("image/jpeg")
    case "pdf":
        print(f"application/{extension}")
    case "txt":
        print("text/plain")
    case "zip":
        print("application/zip")
    case _:
        print("application/octet-stream")

