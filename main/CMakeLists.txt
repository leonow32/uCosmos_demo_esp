# See the build system documentation in IDF programming guide
# for more information about component CMakeLists.txt files.

idf_component_register(

	SRCS 
		"main.cpp"

		# "cipher_aes128/aes128_cbc.cpp"
		# "cipher_aes128/aes128_cbc_soft.cpp"
		# "cipher_aes128/aes128_ecb.cpp"
		# "cipher_aes128/aes128_ecb_soft.cpp"
		# "cipher_aes128/aes128_demo.cpp"


		# "cipher_sbox/sbox.cpp"
		# "cipher_sbox/sbox_demo.cpp"


		# "crc/crc.cpp"
		# "crc/crc_demo.cpp"

		

		# "filter_iir/iir.cpp"
		# "filter_iir/iir_demo.cpp"
		

		
		# "uCosmos/uCosmos.cpp"
		# "uCosmos/uCosmos_commands.cpp"

	INCLUDE_DIRS        # optional, add here public include directories
		"."

	PRIV_INCLUDE_DIRS   # optional, add here private include directories
	REQUIRES            # optional, list the public requirements (component names)
	PRIV_REQUIRES       # optional, list the private requirements
)

# spiffs_create_partition_image(storage ../storage FLASH_IN_PROJECT)
