"""مولّد تلقائياً — مكتبة files_com_mcp لـ APL.

مكتبة files_com_mcp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية files_com_mcp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILES_COM_MCP_FUNCS = {
    "فيليس_كوم_مكب_إنشاء_مكب": "files_com_mcp.create_mcp",
    "فيليس_كوم_مكب_اوثوريد_تولس_تشيك_بلاتفورم_ستاتوس_تشيك_بلاتفورم_ستاتوس": "files_com_mcp.authored_tools.check_platform_status.check_platform_status",
    "فيليس_كوم_مكب_اوثوريد_تولس_تشيك_بلاتفورم_ستاتوس_ريجيستير_تولس": "files_com_mcp.authored_tools.check_platform_status.register_tools",
    "فيليس_كوم_مكب_اوثوريد_تولس_ديبوج_ريجيستير_تولس": "files_com_mcp.authored_tools.debug.register_tools",
    "فيليس_كوم_مكب_اوثوريد_تولس_ديبوج_هيلو_ورلد": "files_com_mcp.authored_tools.debug.hello_world",
    "فيليس_كوم_مكب_اوثوريد_تولس_لوكال_ترانسفير_دونلود_ملف_إلى_لوكال": "files_com_mcp.authored_tools.local_transfer.download_file_to_local",
    "فيليس_كوم_مكب_اوثوريد_تولس_لوكال_ترانسفير_ريجيستير_تولس": "files_com_mcp.authored_tools.local_transfer.register_tools",
    "فيليس_كوم_مكب_اوثوريد_تولس_لوكال_ترانسفير_وبلود_ملف_فروم_لوكال": "files_com_mcp.authored_tools.local_transfer.upload_file_from_local",
    "فيليس_كوم_مكب_باتشيس_بيثون_سدك_باتش_باتشيد_ريكويست_هيديرس": "files_com_mcp.patches.python_sdk_patch.patched_request_headers",
    "فيليس_كوم_مكب_باتشيس_بيثون_سدك_باتش_باتشيد_سيند_ريكويست": "files_com_mcp.patches.python_sdk_patch.patched_send_request",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ابي_ريكويست_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.api_request_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ابي_ريكويست_سجل_قائمة_ابي_ريكويست_سجل": "files_com_mcp.generated_tools.api_request_log.list_api_request_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اكتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.action_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اكتيون_سجل_قائمة_اكتيون_سجل": "files_com_mcp.generated_tools.action_log.list_action_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتباوند_كونيكتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.outbound_connection_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتباوند_كونيكتيون_سجل_قائمة_اوتباوند_كونيكتيون_سجل": "files_com_mcp.generated_tools.outbound_connection_log.list_outbound_connection_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتوماتيون_جد_اوتوماتيون": "files_com_mcp.generated_tools.automation.find_automation",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتوماتيون_ريجيستير_تولس": "files_com_mcp.generated_tools.automation.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتوماتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.automation_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتوماتيون_سجل_قائمة_اوتوماتيون_سجل": "files_com_mcp.generated_tools.automation_log.list_automation_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_اوتوماتيون_قائمة_اوتوماتيون": "files_com_mcp.generated_tools.automation.list_automation",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوبليك_هوستينج_ريكويست_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.public_hosting_request_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوبليك_هوستينج_ريكويست_سجل_قائمة_بوبليك_هوستينج_ريكويست_سجل": "files_com_mcp.generated_tools.public_hosting_request_log.list_public_hosting_request_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_إنشاء_بوندل": "files_com_mcp.generated_tools.bundle.create_bundle",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_احذف_بوندل": "files_com_mcp.generated_tools.bundle.delete_bundle",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_جد_بوندل": "files_com_mcp.generated_tools.bundle.find_bundle",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_حدّث_بوندل": "files_com_mcp.generated_tools.bundle.update_bundle",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_دونلود_ريجيستير_تولس": "files_com_mcp.generated_tools.bundle_download.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_دونلود_قائمة_بوندل_دونلود": "files_com_mcp.generated_tools.bundle_download.list_bundle_download",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_ريجيستراتيون_ريجيستير_تولس": "files_com_mcp.generated_tools.bundle_registration.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_ريجيستراتيون_قائمة_بوندل_ريجيستراتيون": "files_com_mcp.generated_tools.bundle_registration.list_bundle_registration",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_ريجيستير_تولس": "files_com_mcp.generated_tools.bundle.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_ريسيبينت_إنشاء_بوندل_ريسيبينت": "files_com_mcp.generated_tools.bundle_recipient.create_bundle_recipient",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_ريسيبينت_ريجيستير_تولس": "files_com_mcp.generated_tools.bundle_recipient.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_ريسيبينت_قائمة_بوندل_ريسيبينت": "files_com_mcp.generated_tools.bundle_recipient.list_bundle_recipient",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_قائمة_بوندل": "files_com_mcp.generated_tools.bundle.list_bundle",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_نوتيفيكاتيون_إنشاء_بوندل_نوتيفيكاتيون": "files_com_mcp.generated_tools.bundle_notification.create_bundle_notification",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_نوتيفيكاتيون_احذف_بوندل_نوتيفيكاتيون": "files_com_mcp.generated_tools.bundle_notification.delete_bundle_notification",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_نوتيفيكاتيون_جد_بوندل_نوتيفيكاتيون": "files_com_mcp.generated_tools.bundle_notification.find_bundle_notification",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_نوتيفيكاتيون_حدّث_بوندل_نوتيفيكاتيون": "files_com_mcp.generated_tools.bundle_notification.update_bundle_notification",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_نوتيفيكاتيون_ريجيستير_تولس": "files_com_mcp.generated_tools.bundle_notification.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بوندل_نوتيفيكاتيون_قائمة_بوندل_نوتيفيكاتيون": "files_com_mcp.generated_tools.bundle_notification.list_bundle_notification",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بيرميسيون_إنشاء_بيرميسيون": "files_com_mcp.generated_tools.permission.create_permission",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بيرميسيون_احذف_بيرميسيون": "files_com_mcp.generated_tools.permission.delete_permission",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بيرميسيون_ريجيستير_تولس": "files_com_mcp.generated_tools.permission.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_بيرميسيون_قائمة_بيرميسيون": "files_com_mcp.generated_tools.permission.list_permission",
    "فيليس_كوم_مكب_جينيراتيد_تولس_تزامن_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.sync_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_تزامن_سجل_قائمة_تزامن_سجل": "files_com_mcp.generated_tools.sync_log.list_sync_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_جمّع_إنشاء_جمّع": "files_com_mcp.generated_tools.group.create_group",
    "فيليس_كوم_مكب_جينيراتيد_تولس_جمّع_احذف_جمّع": "files_com_mcp.generated_tools.group.delete_group",
    "فيليس_كوم_مكب_جينيراتيد_تولس_جمّع_جد_جمّع": "files_com_mcp.generated_tools.group.find_group",
    "فيليس_كوم_مكب_جينيراتيد_تولس_جمّع_حدّث_جمّع": "files_com_mcp.generated_tools.group.update_group",
    "فيليس_كوم_مكب_جينيراتيد_تولس_جمّع_ريجيستير_تولس": "files_com_mcp.generated_tools.group.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_جمّع_قائمة_جمّع": "files_com_mcp.generated_tools.group.list_group",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ريموت_سيرفير_جد_ريموت_سيرفير": "files_com_mcp.generated_tools.remote_server.find_remote_server",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ريموت_سيرفير_ريجيستير_تولس": "files_com_mcp.generated_tools.remote_server.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ريموت_سيرفير_قائمة_ريموت_سيرفير": "files_com_mcp.generated_tools.remote_server.list_remote_server",
    "فيليس_كوم_مكب_جينيراتيد_تولس_سفتب_اكتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.sftp_action_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_سفتب_اكتيون_سجل_قائمة_سفتب_اكتيون_سجل": "files_com_mcp.generated_tools.sftp_action_log.list_sftp_action_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_سيتينجس_تشانج_ريجيستير_تولس": "files_com_mcp.generated_tools.settings_change.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_سيتينجس_تشانج_قائمة_سيتينجس_تشانج": "files_com_mcp.generated_tools.settings_change.list_settings_change",
    "فيليس_كوم_مكب_جينيراتيد_تولس_سيم_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.scim_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_سيم_سجل_قائمة_سيم_سجل": "files_com_mcp.generated_tools.scim_log.list_scim_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_فتب_اكتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.ftp_action_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_فتب_اكتيون_سجل_قائمة_فتب_اكتيون_سجل": "files_com_mcp.generated_tools.ftp_action_log.list_ftp_action_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_فولدير_إنشاء_فولدير": "files_com_mcp.generated_tools.folder.create_folder",
    "فيليس_كوم_مكب_جينيراتيد_تولس_فولدير_ريجيستير_تولس": "files_com_mcp.generated_tools.folder.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_فولدير_قائمة_فور_فولدير": "files_com_mcp.generated_tools.folder.list_for_folder",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_احذف_ملف": "files_com_mcp.generated_tools.file.delete_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_اضمم_قائمة_كونتينتس_ملف": "files_com_mcp.generated_tools.file.zip_list_contents_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_اضمم_ملف": "files_com_mcp.generated_tools.file.zip_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_انسخ_ملف": "files_com_mcp.generated_tools.file.copy_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_بداية_احذف_ملف": "files_com_mcp.generated_tools.file.begin_delete_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_ترانسفورم_ملف": "files_com_mcp.generated_tools.file.transform_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_جبج_ديكريبت_ملف": "files_com_mcp.generated_tools.file.gpg_decrypt_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_جبج_ينكريبت_ملف": "files_com_mcp.generated_tools.file.gpg_encrypt_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_جد_ملف": "files_com_mcp.generated_tools.file.find_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_ريجيستير_تولس": "files_com_mcp.generated_tools.file.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_فك_الضم_ملف": "files_com_mcp.generated_tools.file.unzip_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_موف_ملف": "files_com_mcp.generated_tools.file.move_file",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_ميجراتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.file_migration_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ملف_ميجراتيون_سجل_قائمة_ملف_ميجراتيون_سجل": "files_com_mcp.generated_tools.file_migration_log.list_file_migration_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_هيستوري_ريجيستير_تولس": "files_com_mcp.generated_tools.history.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_هيستوري_قائمة_فور_فولدير_هيستوري": "files_com_mcp.generated_tools.history.list_for_folder_history",
    "فيليس_كوم_مكب_جينيراتيد_تولس_هيستوري_قائمة_فور_ملف_هيستوري": "files_com_mcp.generated_tools.history.list_for_file_history",
    "فيليس_كوم_مكب_جينيراتيد_تولس_هيستوري_قائمة_فور_وسير_هيستوري": "files_com_mcp.generated_tools.history.list_for_user_history",
    "فيليس_كوم_مكب_جينيراتيد_تولس_هيستوري_قائمة_لوجينس_هيستوري": "files_com_mcp.generated_tools.history.list_logins_history",
    "فيليس_كوم_مكب_جينيراتيد_تولس_هيستوري_قائمة_هيستوري": "files_com_mcp.generated_tools.history.list_history",
    "فيليس_كوم_مكب_جينيراتيد_تولس_وسير_إنشاء_وسير": "files_com_mcp.generated_tools.user.create_user",
    "فيليس_كوم_مكب_جينيراتيد_تولس_وسير_احذف_وسير": "files_com_mcp.generated_tools.user.delete_user",
    "فيليس_كوم_مكب_جينيراتيد_تولس_وسير_جد_وسير": "files_com_mcp.generated_tools.user.find_user",
    "فيليس_كوم_مكب_جينيراتيد_تولس_وسير_حدّث_وسير": "files_com_mcp.generated_tools.user.update_user",
    "فيليس_كوم_مكب_جينيراتيد_تولس_وسير_ريجيستير_تولس": "files_com_mcp.generated_tools.user.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_وسير_قائمة_وسير": "files_com_mcp.generated_tools.user.list_user",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ويب_داف_اكتيون_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.web_dav_action_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ويب_داف_اكتيون_سجل_قائمة_ويب_داف_اكتيون_سجل": "files_com_mcp.generated_tools.web_dav_action_log.list_web_dav_action_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_يكسافاولت_ابي_ريكويست_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.exavault_api_request_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_يكسافاولت_ابي_ريكويست_سجل_قائمة_يكسافاولت_ابي_ريكويست_سجل": "files_com_mcp.generated_tools.exavault_api_request_log.list_exavault_api_request_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_يكستيرنال_يفينت_ريجيستير_تولس": "files_com_mcp.generated_tools.external_event.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_يكستيرنال_يفينت_قائمة_يكستيرنال_يفينت": "files_com_mcp.generated_tools.external_event.list_external_event",
    "فيليس_كوم_مكب_جينيراتيد_تولس_يميل_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.email_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_يميل_سجل_قائمة_يميل_سجل": "files_com_mcp.generated_tools.email_log.list_email_log",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ينباوند_س_3_سجل_ريجيستير_تولس": "files_com_mcp.generated_tools.inbound_s3_log.register_tools",
    "فيليس_كوم_مكب_جينيراتيد_تولس_ينباوند_س_3_سجل_قائمة_ينباوند_س_3_سجل": "files_com_mcp.generated_tools.inbound_s3_log.list_inbound_s3_log",
    "فيليس_كوم_مكب_سدك_ريكويست_موتاتور_ابلي_سدك_ريكويست_موتاتور": "files_com_mcp.sdk_request_mutator.apply_sdk_request_mutator",
    "فيليس_كوم_مكب_سدك_ريكويست_موتاتور_ضبط_سدك_ريكويست_موتاتور": "files_com_mcp.sdk_request_mutator.set_sdk_request_mutator",
    "فيليس_كوم_مكب_سدك_كالس_استدعاء_فيليس_ابي": "files_com_mcp.sdk_calls.call_files_api",
    "فيليس_كوم_مكب_سيرفير_إنشاء_مكب": "files_com_mcp.server.create_mcp",
    "فيليس_كوم_مكب_سيرفير_حمّل_تولس": "files_com_mcp.server.load_tools",
    "فيليس_كوم_مكب_سيرفير_شغّل_ستديو": "files_com_mcp.server.run_stdio",
    "فيليس_كوم_مكب_فراميورك_ريكوير_سوبورتيد_فراميورك": "files_com_mcp.framework.require_supported_framework",
    "فيليس_كوم_مكب_لوكال_باثس_ريسولف_لوكال_مسار": "files_com_mcp.local_paths.resolve_local_path",
    "فيليس_كوم_مكب_لوكال_باثس_كونفيجوريد_لوكال_روت": "files_com_mcp.local_paths.configured_local_root",
    "فيليس_كوم_مكب_لوكال_باثس_لوكال_مسار_خطأ": "files_com_mcp.local_paths.LocalPathError",
    "فيليس_كوم_مكب_وتيلس_كويرك_جسون": "files_com_mcp.utils.coerce_json",
    "فيليس_كوم_مكب_وتيلس_وبجيكت_قائمة_إلى_ماركدون_تابل": "files_com_mcp.utils.object_list_to_markdown_table",
}

FILES_COM_MCP_CONSTS = {
    "فيليس_كوم_مكب_سدك_كالس_ميسينج_API_KEY_HINT": "files_com_mcp.sdk_calls.MISSING_API_KEY_HINT",
    "فيليس_كوم_مكب_سيرفير_TYPE_تشيكينج": "files_com_mcp.server.TYPE_CHECKING",
    "فيليس_كوم_مكب_وتيلس_MAX_CELL_LEN": "files_com_mcp.utils.MAX_CELL_LEN",
}

IMPORT_MODULES = ['files_com_mcp', 'files_com_mcp.authored_tools.check_platform_status', 'files_com_mcp.authored_tools.debug', 'files_com_mcp.authored_tools.local_transfer', 'files_com_mcp.framework', 'files_com_mcp.generated_tools.action_log', 'files_com_mcp.generated_tools.api_request_log', 'files_com_mcp.generated_tools.automation', 'files_com_mcp.generated_tools.automation_log', 'files_com_mcp.generated_tools.bundle', 'files_com_mcp.generated_tools.bundle_download', 'files_com_mcp.generated_tools.bundle_notification', 'files_com_mcp.generated_tools.bundle_recipient', 'files_com_mcp.generated_tools.bundle_registration', 'files_com_mcp.generated_tools.email_log', 'files_com_mcp.generated_tools.exavault_api_request_log', 'files_com_mcp.generated_tools.external_event', 'files_com_mcp.generated_tools.file', 'files_com_mcp.generated_tools.file_migration_log', 'files_com_mcp.generated_tools.folder', 'files_com_mcp.generated_tools.ftp_action_log', 'files_com_mcp.generated_tools.group', 'files_com_mcp.generated_tools.history', 'files_com_mcp.generated_tools.inbound_s3_log', 'files_com_mcp.generated_tools.outbound_connection_log', 'files_com_mcp.generated_tools.permission', 'files_com_mcp.generated_tools.public_hosting_request_log', 'files_com_mcp.generated_tools.remote_server', 'files_com_mcp.generated_tools.scim_log', 'files_com_mcp.generated_tools.settings_change', 'files_com_mcp.generated_tools.sftp_action_log', 'files_com_mcp.generated_tools.sync_log', 'files_com_mcp.generated_tools.user', 'files_com_mcp.generated_tools.web_dav_action_log', 'files_com_mcp.local_paths', 'files_com_mcp.patches.python_sdk_patch', 'files_com_mcp.sdk_calls', 'files_com_mcp.sdk_request_mutator', 'files_com_mcp.server', 'files_com_mcp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:files_com_mcp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILES_COM_MCP_HELP = [
    "# files_com_mcp - مكتبة files_com_mcp للغة APL",
]

_FILES_COM_MCP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _files_com_mcp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILES_COM_MCP_CONSTS:
        return FILES_COM_MCP_CONSTS[word]
    if word in FILES_COM_MCP_FUNCS:
        return FILES_COM_MCP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILES_COM_MCP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILES_COM_MCP_TOKEN.sub(_files_com_mcp_replace, text)
