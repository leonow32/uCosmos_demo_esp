static const char *TAG = "main";
#define LOG_LOCAL_LEVEL ESP_LOG_VERBOSE

// ========================================
// ESP Includes
// ========================================

#include <stdio.h>


extern "C" void app_main(void) {
	// const esp_app_desc_t * app_desc = esp_app_get_description();
	// ESP_LOGW(TAG, "Product: %s", app_desc->project_name);
	// ESP_LOGW(TAG, "Version: %s", app_desc->version);

	printf("Hello world\n");
	
}

extern "C" void esp_task_wdt_isr_user_handler(void) {
	printf("esp_task_wdt_isr_user_handler\n");
	// ESP_LOGW(TAG, "esp_task_wdt_isr_user_handler");
}
