# See the build system documentation in IDF programming guide
# for more information about component CMakeLists.txt files.

idf_component_register(

	SRCS 
		"main.cpp"

		"cipher_aes128/aes128_cbc_esp32.cpp"
		"cipher_aes128/aes128_cbc_soft.cpp"
		"cipher_aes128/aes128_ecb_esp32.cpp"
		"cipher_aes128/aes128_ecb_soft.cpp"
		"cipher_aes128/aes128_demo.cpp"

		"cipher_sbox/sbox.cpp"
		"cipher_sbox/sbox_demo.cpp"

		"crc/crc.cpp"
		"crc/crc_demo.cpp"

		"filter_iir/iir_demo.cpp"
		
		"player/player.cpp"
		"player/player_demo.cpp"
		"_config/player_melodies.cpp"

		"storage/storage.cpp"
		"storage/storage_demo.cpp"

		"tools_esp32/tools_esp32.cpp"

		"tools_rp/tools_rp.cpp"
		
		"uCosmos/commands.cpp"
		"uCosmos/console.cpp"
		"uCosmos/hal.cpp"
		"uCosmos/task.cpp"
		"uCosmos/uCosmos.cpp"

	INCLUDE_DIRS        # optional, add here public include directories
		"."

	PRIV_INCLUDE_DIRS   # optional, add here private include directories
	REQUIRES            # optional, list the public requirements (component names)
	PRIV_REQUIRES       # optional, list the private requirements
		# esp_driver_ledc
		# esp_driver_uart
		# esp_hw_support
		# esp_system
		# esp_timer
		# freertos
		# heap
		# log
		# mbedtls
		# nvs_flash
)

# spiffs_create_partition_image(storage ../storage FLASH_IN_PROJECT)
