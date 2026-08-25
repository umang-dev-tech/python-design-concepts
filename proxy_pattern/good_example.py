import time
class HighResolution:
    def __init__(self, file_name: str):
        self.__file_name = file_name
        self.__image_data = None 

        self._load_from_disk()


    def _load_from_disk(self):
        time.sleep(1)
        self.__image_data = f"[[ Loaded image data of {self.__file_name} ]]"
        print(f"Loaded {self.__file_name} from disk")


    def display(self):
        print(f"{self.__file_name} has image data {self.__image_data}")


class ImageProxy:
    def __init__(self, file_name: str):
        self.__file_name = file_name
        self.__real_image = None

    def display(self):
        if self.__real_image is None: 
            self.__real_image = HighResolution(self.__file_name)
        self.__real_image.display()



class PhotoGallery:
    def __init__(self):
        self.__images: list[ImageProxy] = []


    def add_image(self, file_name: str):
        image_proxy = ImageProxy(file_name)
        self.__images.append(image_proxy)

    def display_gallery(self):
        for image in self.__images:
            image.display()

    def show_image(self, index: int):
        self.__images[index - 1].display()


start_time = time.time()
photo_gallery = PhotoGallery()
photo_gallery.add_image("image1.png")
photo_gallery.add_image("image2.png")
photo_gallery.add_image("image3.png")
photo_gallery.add_image("image4.png")
photo_gallery.add_image("image5.png")
end_time = time.time()
print(end_time - start_time)
photo_gallery.show_image(2)