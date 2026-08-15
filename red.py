import cv2
import numpy as np

for i in range(20):

	input_file = f"{i}.jpg"
	output_file = f"{i}reds.jpg"

	image = cv2.imread(input_file)

	if image is None:
        	print(f"File not found: {input_file}")
        	continue

	output = np.zeros_like(image)

	height, width, channel = image.shape

	for y in range(height):

		for x in range(width//4):

			b, g, r = image[y, x]

			if r > 10 and r > g*2 and r > b*2:
				new_r = int(255)
				new_g = int(0)
				new_b = int(0)

				output[y, x] = [new_b, new_g, new_r]

			else:
				output[y, x] = [b, g, r]

		for x in range(width//4, width):

			b, g, r = image[y, x]
			output[y, x] = [b, g, r]

	cv2.imwrite(output_file, output)
			