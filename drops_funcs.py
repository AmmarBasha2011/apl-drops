"""مولّد تلقائياً — مكتبة drops لـ APL.

مكتبة drops للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية drops، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DROPS_FUNCS = {
    "دروبس_كونسول_بكج_إعداد_جلب_كونف": "drops.console.pkg.config.get_conf",
    "دروبس_كونسول_بكج_إعداد_جلب_ينف": "drops.console.pkg.config.get_env",
    "دروبس_كونسول_بكج_إعداد_جين_ينف_حسب_ارجس": "drops.console.pkg.config.gen_env_by_args",
    "دروبس_كونسول_بكج_إعداد_كونف": "drops.console.pkg.config.Conf",
    "دروبس_كونسول_بكج_إعداد_كونف_احذف_ينف": "drops.console.pkg.config.Conf.remove_env",
    "دروبس_كونسول_بكج_إعداد_كونف_افتح": "drops.console.pkg.config.Conf.open",
    "دروبس_كونسول_بكج_إعداد_كونف_بروجيكت_اسم": "drops.console.pkg.config.Conf.project_name",
    "دروبس_كونسول_بكج_إعداد_كونف_برينت_مينلينجث": "drops.console.pkg.config.Conf.print_minlength",
    "دروبس_كونسول_بكج_إعداد_كونف_برينت_هوست": "drops.console.pkg.config.Conf.print_host",
    "دروبس_كونسول_بكج_إعداد_كونف_برينت_ينف": "drops.console.pkg.config.Conf.print_env",
    "دروبس_كونسول_بكج_إعداد_كونف_جلب_افتراضي_ينف": "drops.console.pkg.config.Conf.get_default_env",
    "دروبس_كونسول_بكج_إعداد_كونف_جلب_سوبروجيكتس": "drops.console.pkg.config.Conf.get_subprojects",
    "دروبس_كونسول_بكج_إعداد_كونف_جلب_ينف": "drops.console.pkg.config.Conf.get_env",
    "دروبس_كونسول_بكج_إعداد_كونف_ساف": "drops.console.pkg.config.Conf.save",
    "دروبس_كونسول_بكج_إعداد_كونف_ضبط_بروجيكت_اسم": "drops.console.pkg.config.Conf.set_project_name",
    "دروبس_كونسول_بكج_إعداد_كونف_ضبط_سوبروجيكتس": "drops.console.pkg.config.Conf.set_subprojects",
    "دروبس_كونسول_بكج_إعداد_كونف_ضبط_ينف": "drops.console.pkg.config.Conf.set_env",
    "دروبس_كونسول_بكج_إعداد_كونف_لس": "drops.console.pkg.config.Conf.ls",
    "دروبس_كونسول_بكج_إعداد_كونف_يملك_افتراضي_ينف": "drops.console.pkg.config.Conf.has_default_env",
    "دروبس_كونسول_بكج_إعداد_كونف_يملك_ينف": "drops.console.pkg.config.Conf.has_env",
    "دروبس_كونسول_بكج_إعداد_كونف_ينيت_تيمبلات": "drops.console.pkg.config.Conf.init_template",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت": "drops.console.pkg.config.Environment",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_إلى_كونف": "drops.console.pkg.config.Environment.to_conf",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_اربط_ديبلوي_مسار": "drops.console.pkg.config.Environment.join_deploy_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_اربط_مسار": "drops.console.pkg.config.Environment.join_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_جلب_ديبلوي_مسار": "drops.console.pkg.config.Environment.get_deploy_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_دوكير_كمد_تيمبلات": "drops.console.pkg.config.Environment.docker_cmd_template",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_دوكير_كومبوس_مسار": "drops.console.pkg.config.Environment.docker_compose_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_ريليس_مسار": "drops.console.pkg.config.Environment.release_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_ريليس_مسار_دير": "drops.console.pkg.config.Environment.release_path_dir",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_سيرفيرس_مسار": "drops.console.pkg.config.Environment.servers_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_سيرفيرس_مسار_دير": "drops.console.pkg.config.Environment.servers_path_dir",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_ضبط_ديبلوي_مسار": "drops.console.pkg.config.Environment.set_deploy_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_فار_مسار": "drops.console.pkg.config.Environment.var_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_فار_مسار_دير": "drops.console.pkg.config.Environment.var_path_dir",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_فولوميس_مسار": "drops.console.pkg.config.Environment.volumes_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_فولوميس_مسار_دير": "drops.console.pkg.config.Environment.volumes_path_dir",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_كمد_تيمبلات": "drops.console.pkg.config.Environment.cmd_template",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_كونتينير_مسار": "drops.console.pkg.config.Environment.container_path",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_كونتينير_مسار_دير": "drops.console.pkg.config.Environment.container_path_dir",
    "دروبس_كونسول_بكج_إعداد_ينفيرونمينت_مسار_اربط": "drops.console.pkg.config.Environment.path_join",
    "دروبس_كونسول_بكج_بيز_أضف_ارج_فورك": "drops.console.pkg.biz.add_arg_force",
    "دروبس_كونسول_بكج_بيز_أضف_ارج_كونتينير": "drops.console.pkg.biz.add_arg_container",
    "دروبس_كونسول_بكج_بيز_أضف_كونتينير_ارج": "drops.console.pkg.biz.add_container_arg",
    "دروبس_كونسول_بكج_بيز_باكوب": "drops.console.pkg.biz.backup",
    "دروبس_كونسول_بكج_بيز_بويلد_سرك": "drops.console.pkg.biz.build_src",
    "دروبس_كونسول_بكج_بيز_جديد_بروجيكت": "drops.console.pkg.biz.new_project",
    "دروبس_كونسول_بكج_بيز_جيت": "drops.console.pkg.biz.git",
    "دروبس_كونسول_بكج_بيز_دوكير_كومبوس_كمد": "drops.console.pkg.biz.docker_compose_cmd",
    "دروبس_كونسول_بكج_بيز_ديتيرمين_دروبس_فولدير": "drops.console.pkg.biz.determine_drops_folder",
    "دروبس_كونسول_بكج_بيز_ديتيكتيون_كمد": "drops.console.pkg.biz.detection_cmd",
    "دروبس_كونسول_بكج_بيز_رسينك": "drops.console.pkg.biz.rsync",
    "دروبس_كونسول_بكج_بيز_رسينك_2_ريموتيلي": "drops.console.pkg.biz.rsync2remotely",
    "دروبس_كونسول_بكج_بيز_رسينك_باكوب": "drops.console.pkg.biz.rsync_backup",
    "دروبس_كونسول_بكج_بيز_رسينك_دوكير": "drops.console.pkg.biz.rsync_docker",
    "دروبس_كونسول_بكج_بيز_رسينك_ريليس": "drops.console.pkg.biz.rsync_release",
    "دروبس_كونسول_بكج_بيز_رسينك_سكريبت": "drops.console.pkg.biz.rsync_script",
    "دروبس_كونسول_بكج_بيز_رسينك_سيرفيرس": "drops.console.pkg.biz.rsync_servers",
    "دروبس_كونسول_بكج_بيز_رسينك_فار": "drops.console.pkg.biz.rsync_var",
    "دروبس_كونسول_بكج_بيز_رسينك_فولوميس": "drops.console.pkg.biz.rsync_volumes",
    "دروبس_كونسول_بكج_بيز_رسينك_وبس": "drops.console.pkg.biz.rsync_ops",
    "دروبس_كونسول_بكج_بيز_سش_شيل": "drops.console.pkg.biz.ssh_shell",
    "دروبس_كونسول_بكج_بيز_كلين_وب": "drops.console.pkg.biz.clean_up",
    "دروبس_كونسول_بكج_بيز_كوماند_يكسيستس": "drops.console.pkg.biz.command_exists",
    "دروبس_كونسول_بكج_بيز_مكدير_ديبلوي_مسار": "drops.console.pkg.biz.mkdir_deploy_path",
    "دروبس_كونسول_بكج_بيز_ملف_سيستيم_يفينت_هاندير": "drops.console.pkg.biz.FileSystemEventHander",
    "دروبس_كونسول_بكج_بيز_ملف_سيستيم_يفينت_هاندير_عند_أي_يفينت": "drops.console.pkg.biz.FileSystemEventHander.on_any_event",
    "دروبس_كونسول_بكج_بيز_واتش_مسار": "drops.console.pkg.biz.watch_path",
    "دروبس_كونسول_بكج_بيز_وسير_كونفيرم": "drops.console.pkg.biz.user_confirm",
    "دروبس_كونسول_بكج_بيز_يكسيك": "drops.console.pkg.biz.exec",
    "دروبس_كونسول_بكج_بيز_ينيت_بروجيكت": "drops.console.pkg.biz.init_project",
    "دروبس_كونسول_بكج_سجل_تراك": "drops.console.pkg.log.trace",
    "دروبس_كونسول_بكج_سجل_خطأ": "drops.console.pkg.log.error",
    "دروبس_كونسول_بكج_سجل_ديبوج": "drops.console.pkg.log.debug",
    "دروبس_كونسول_بكج_سجل_شغّل": "drops.console.pkg.log.run",
    "دروبس_كونسول_بكج_سجل_ضبط_ليفيل": "drops.console.pkg.log.set_level",
    "دروبس_كونسول_بكج_سجل_ضبط_ليفيل_نص": "drops.console.pkg.log.set_level_str",
    "دروبس_كونسول_بكج_سجل_فاتال": "drops.console.pkg.log.fatal",
    "دروبس_كونسول_بكج_سجل_معلومات": "drops.console.pkg.log.info",
    "دروبس_كونسول_بكج_سجل_وارن": "drops.console.pkg.log.warn",
    "دروبس_كونسول_بكج_سيستيم_SSH": "drops.console.pkg.system.SSH",
    "دروبس_كونسول_بكج_سيستيم_SSH_يكسيد": "drops.console.pkg.system.SSH.exed",
    "دروبس_كونسول_بكج_سيستيم_SSH_يكسيك": "drops.console.pkg.system.SSH.exec",
    "دروبس_كونسول_بكج_سيستيم_سيستيم": "drops.console.pkg.system.system",
    "دروبس_كونسول_بكج_كمد_أضف_إيقاف_كمد": "drops.console.pkg.cmd.add_stop_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_باكوب_كمد": "drops.console.pkg.cmd.add_backup_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_بدء_كمد": "drops.console.pkg.cmd.add_start_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_بروجيكت_كمد": "drops.console.pkg.cmd.add_project_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_بس_كمد": "drops.console.pkg.cmd.add_ps_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_بول_كمد": "drops.console.pkg.cmd.add_pull_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_بويلد_كمد": "drops.console.pkg.cmd.add_build_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_تزامن_كمد": "drops.console.pkg.cmd.add_sync_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_جديد_كمد": "drops.console.pkg.cmd.add_new_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_جيت_كمد": "drops.console.pkg.cmd.add_git_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ديبلوي_كمد": "drops.console.pkg.cmd.add_deploy_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ديبلوي_هتبس_سيرت_كمد": "drops.console.pkg.cmd.add_deploy_https_cert_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_رم_كمد": "drops.console.pkg.cmd.add_rm_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ريديبلوي_كمد": "drops.console.pkg.cmd.add_redeploy_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ريستارت_كمد": "drops.console.pkg.cmd.add_restart_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_سكريبت_كمد": "drops.console.pkg.cmd.add_script_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_سوبروجيكت_كمد": "drops.console.pkg.cmd.add_subproject_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_فيرسيون_كمد": "drops.console.pkg.cmd.add_version_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_كلين_وب_كمد": "drops.console.pkg.cmd.add_clean_up_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_كيل_كمد": "drops.console.pkg.cmd.add_kill_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_لوجس_كمد": "drops.console.pkg.cmd.add_logs_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_لوجين_كمد": "drops.console.pkg.cmd.add_login_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_نجينكس_ريلود_كمد": "drops.console.pkg.cmd.add_nginx_reload_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_نجينكس_فورك_ريلود_كمد": "drops.console.pkg.cmd.add_nginx_force_reload_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_واتش_كمد": "drops.console.pkg.cmd.add_watch_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_وب_كمد": "drops.console.pkg.cmd.add_up_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ونديبلوي_كمد": "drops.console.pkg.cmd.add_undeploy_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_يتشو_باثس_كمد": "drops.console.pkg.cmd.add_echo_paths_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_يكسيك_كمد": "drops.console.pkg.cmd.add_exec_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ينف_كمد": "drops.console.pkg.cmd.add_env_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ينيت_كمد": "drops.console.pkg.cmd.add_init_cmd",
    "دروبس_كونسول_بكج_كمد_أضف_ينيت_ينف_ديبيان_كمد": "drops.console.pkg.cmd.add_init_env_debian_cmd",
    "دروبس_كونسول_بكج_كمد_إيقاف_كمد": "drops.console.pkg.cmd.stop_cmd",
    "دروبس_كونسول_بكج_كمد_باكوب_كمد": "drops.console.pkg.cmd.backup_cmd",
    "دروبس_كونسول_بكج_كمد_بدء_كمد": "drops.console.pkg.cmd.start_cmd",
    "دروبس_كونسول_بكج_كمد_بروجيكت_كمد": "drops.console.pkg.cmd.project_cmd",
    "دروبس_كونسول_بكج_كمد_بس_كمد": "drops.console.pkg.cmd.ps_cmd",
    "دروبس_كونسول_بكج_كمد_بول_كمد": "drops.console.pkg.cmd.pull_cmd",
    "دروبس_كونسول_بكج_كمد_بويلد_كمد": "drops.console.pkg.cmd.build_cmd",
    "دروبس_كونسول_بكج_كمد_تزامن_كمد": "drops.console.pkg.cmd.sync_cmd",
    "دروبس_كونسول_بكج_كمد_جديد_كلين_وب_كمد": "drops.console.pkg.cmd.new_clean_up_cmd",
    "دروبس_كونسول_بكج_كمد_جديد_كمد": "drops.console.pkg.cmd.new_cmd",
    "دروبس_كونسول_بكج_كمد_جيت_كمد": "drops.console.pkg.cmd.git_cmd",
    "دروبس_كونسول_بكج_كمد_ديبلوي_كمد": "drops.console.pkg.cmd.deploy_cmd",
    "دروبس_كونسول_بكج_كمد_ديبلوي_هتبس_سيرت_كمد": "drops.console.pkg.cmd.deploy_https_cert_cmd",
    "دروبس_كونسول_بكج_كمد_ديبلوي_يتشو_باثس_كمد": "drops.console.pkg.cmd.deploy_echo_paths_cmd",
    "دروبس_كونسول_بكج_كمد_رم_كمد": "drops.console.pkg.cmd.rm_cmd",
    "دروبس_كونسول_بكج_كمد_ريديبلوي_كمد": "drops.console.pkg.cmd.redeploy_cmd",
    "دروبس_كونسول_بكج_كمد_ريستارت_كمد": "drops.console.pkg.cmd.restart_cmd",
    "دروبس_كونسول_بكج_كمد_سكريبت_كمد": "drops.console.pkg.cmd.script_cmd",
    "دروبس_كونسول_بكج_كمد_سوبروجيكت_كمد": "drops.console.pkg.cmd.subproject_cmd",
    "دروبس_كونسول_بكج_كمد_فيرسيون_كمد": "drops.console.pkg.cmd.version_cmd",
    "دروبس_كونسول_بكج_كمد_كيل_كمد": "drops.console.pkg.cmd.kill_cmd",
    "دروبس_كونسول_بكج_كمد_لوجس_كمد": "drops.console.pkg.cmd.logs_cmd",
    "دروبس_كونسول_بكج_كمد_لوجين_كمد": "drops.console.pkg.cmd.login_cmd",
    "دروبس_كونسول_بكج_كمد_نجينكس_ريلود_كمد": "drops.console.pkg.cmd.nginx_reload_cmd",
    "دروبس_كونسول_بكج_كمد_نجينكس_فورك_ريلود_كمد": "drops.console.pkg.cmd.nginx_force_reload_cmd",
    "دروبس_كونسول_بكج_كمد_واتش_كمد": "drops.console.pkg.cmd.watch_cmd",
    "دروبس_كونسول_بكج_كمد_وب_كمد": "drops.console.pkg.cmd.up_cmd",
    "دروبس_كونسول_بكج_كمد_ونديبلوي_كمد": "drops.console.pkg.cmd.undeploy_cmd",
    "دروبس_كونسول_بكج_كمد_يكسيك_كمد": "drops.console.pkg.cmd.exec_cmd",
    "دروبس_كونسول_بكج_كمد_ينف_كمد": "drops.console.pkg.cmd.env_cmd",
    "دروبس_كونسول_بكج_كمد_ينيت_كمد": "drops.console.pkg.cmd.init_cmd",
    "دروبس_كونسول_بكج_كمد_ينيت_ينف_ديبيان_كمد": "drops.console.pkg.cmd.init_env_debian_cmd",
    "دروبس_كونسول_بكج_هيلبير_اربط_مسار": "drops.console.pkg.helper.join_path",
    "دروبس_كونسول_بكج_هيلبير_بروسيس": "drops.console.pkg.helper.process",
    "دروبس_كونسول_بكج_هيلبير_بروسيس_أضف_يفينت": "drops.console.pkg.helper.process.add_event",
    "دروبس_كونسول_بكج_هيلبير_بروسيس_إيقاف": "drops.console.pkg.helper.process.stop",
    "دروبس_كونسول_بكج_هيلبير_بروسيس_بدء": "drops.console.pkg.helper.process.start",
    "دروبس_كونسول_بكج_هيلبير_بروسيس_بيريوديك_ريستارت": "drops.console.pkg.helper.process.periodicRestart",
    "دروبس_كونسول_بكج_هيلبير_بروسيس_ريستارت": "drops.console.pkg.helper.process.restart",
    "دروبس_كونسول_بكج_هيلبير_بروسيس_يكسيت": "drops.console.pkg.helper.process.exit",
    "دروبس_كونسول_بكج_ير_إعداد_ملف_الريدي_يكسيستس": "drops.console.pkg.er.ConfigFileAlreadyExists",
    "دروبس_كونسول_بكج_ير_ارجس_خطأ": "drops.console.pkg.er.ArgsError",
    "دروبس_كونسول_بكج_ير_بروجيكت_اسم_كانوت_بي_يمبتي": "drops.console.pkg.er.ProjectNameCannotBeEmpty",
    "دروبس_كونسول_بكج_ير_بود_اند_مفتاح_كانوت_بي_يمبتي": "drops.console.pkg.er.PwdAndKeyCannotBeEmpty",
    "دروبس_كونسول_بكج_ير_ثيس_هل_نوت_دروبس_بروجيكت": "drops.console.pkg.er.ThisIsNotDropsProject",
    "دروبس_كونسول_بكج_ير_دروبس_ير": "drops.console.pkg.er.DropsErr",
    "دروبس_كونسول_بكج_ير_ريموت_مسار_هل_نوت_دروبس_بروجيكت": "drops.console.pkg.er.RemotePathIsNotDropsProject",
    "دروبس_كونسول_بكج_ير_سكريبت_كانوت_يحتوي": "drops.console.pkg.er.ScriptCannotContain",
    "دروبس_كونسول_بكج_ير_كمد_كانوت_يحتوي": "drops.console.pkg.er.CmdCannotContain",
    "دروبس_كونسول_بكج_ير_كمد_نوت_يكسيست": "drops.console.pkg.er.CmdNotExist",
    "دروبس_كونسول_بكج_ير_كمد_يكسيكوتيون_خطأ": "drops.console.pkg.er.CmdExecutionError",
    "دروبس_كونسول_بكج_ير_كونفيجوراتيون_ملف_فورمات_خطأ": "drops.console.pkg.er.ConfigurationFileFormatError",
    "دروبس_كونسول_بكج_ير_كونفيجوراتيون_ملف_ميس_وبج": "drops.console.pkg.er.ConfigurationFileMissObj",
    "دروبس_كونسول_بكج_ير_ملف_ور_دير_الريدي_يكسيستس": "drops.console.pkg.er.FileOrDirAlreadyExists",
    "دروبس_كونسول_بكج_ير_ملف_ور_فولدير_دويس_نوت_يكسيست": "drops.console.pkg.er.FileOrFolderDoesNotExist",
    "دروبس_كونسول_بكج_ير_نو_افتراضي_ينفيرونمينت_هل_ضبط": "drops.console.pkg.er.NoDefaultEnvironmentIsSet",
    "دروبس_كونسول_بكج_ير_نو_بروجيكت_اسم_ور_ديبلويمينت_ضبط": "drops.console.pkg.er.NoProjectNameOrDeploymentSet",
    "دروبس_كونسول_بكج_ير_نو_دروبس_دير_بروجيكت": "drops.console.pkg.er.NoDropsDirProject",
    "دروبس_كونسول_بكج_ير_نو_سوبورتيد_سكريبت_فاوند": "drops.console.pkg.er.NoSupportedScriptFound",
    "دروبس_كونسول_بكج_ير_هوست_يكسيستيد": "drops.console.pkg.er.HostExisted",
    "دروبس_كونسول_بكج_ير_وسير_كانسيل": "drops.console.pkg.er.UserCancel",
    "دروبس_كونسول_بكج_ير_ونسوبورتيد_باكوب_وبجيكت": "drops.console.pkg.er.UnsupportedBackupObject",
    "دروبس_كونسول_بكج_ير_ونسوبورتيد_تزامن_وبجيكت": "drops.console.pkg.er.UnsupportedSyncObject",
    "دروبس_كونسول_بكج_ير_ينف_باراميتير_ريكويريد": "drops.console.pkg.er.EnvParameterRequired",
    "دروبس_كونسول_بكج_ير_ينف_دويس_نوت_يكسيست": "drops.console.pkg.er.EnvDoesNotExist",
    "دروبس_كونسول_بكج_ير_ينف_هوست_سيمولت": "drops.console.pkg.er.EnvHostSimult",
    "دروبس_كونسول_بكج_ينيت_ارجومينت": "drops.console.pkg.init_argument",
    "دروبس_كونسول_تيست_ليب_تشيك_ميسي_كونف": "drops.console.test_lib.check_messy_conf",
    "دروبس_كونسول_تيست_ليب_تشيك_ميسي_ينف": "drops.console.test_lib.check_messy_env",
    "دروبس_كونسول_تيست_ليب_تشيك_ينف": "drops.console.test_lib.check_env",
    "دروبس_كونسول_تيست_ليب_جين_ميسي_ارجس": "drops.console.test_lib.gen_messy_args",
    "دروبس_كونسول_تيست_ليب_راندستر": "drops.console.test_lib.randstr",
    "دروبس_كونسول_تيست_ليب_فيرتوال_وبج": "drops.console.test_lib.virtualObj",
    "دروبس_كونسول_مين_تيست_امسح": "drops.console.main_test.clear",
    "دروبس_كونسول_مين_تيست_بين_ير": "drops.console.main_test.BinErr",
    "دروبس_كونسول_مين_تيست_تيست_بين": "drops.console.main_test.testBin",
    "دروبس_كونسول_مين_تيست_مين": "drops.console.main_test.main",
}

DROPS_CONSTS = {
    "دروبس_كونسول_بكج_إعداد_ENV_TYPE_LOCAL": "drops.console.pkg.config.ENV_TYPE_LOCAL",
    "دروبس_كونسول_بكج_إعداد_ENV_TYPE_احذف": "drops.console.pkg.config.ENV_TYPE_REMOVE",
    "دروبس_كونسول_بكج_سجل_ALL": "drops.console.pkg.log.ALL",
    "دروبس_كونسول_بكج_سجل_DEBUG": "drops.console.pkg.log.DEBUG",
    "دروبس_كونسول_بكج_سجل_ERROR": "drops.console.pkg.log.ERROR",
    "دروبس_كونسول_بكج_سجل_FATAL": "drops.console.pkg.log.FATAL",
    "دروبس_كونسول_بكج_سجل_INFO": "drops.console.pkg.log.INFO",
    "دروبس_كونسول_بكج_سجل_OFF": "drops.console.pkg.log.OFF",
    "دروبس_كونسول_بكج_سجل_TRACE": "drops.console.pkg.log.TRACE",
    "دروبس_كونسول_بكج_سجل_WARN": "drops.console.pkg.log.WARN",
}

IMPORT_MODULES = ['drops', 'drops.console.main', 'drops.console.main_test', 'drops.console.pkg', 'drops.console.pkg.biz', 'drops.console.pkg.cmd', 'drops.console.pkg.config', 'drops.console.pkg.er', 'drops.console.pkg.helper', 'drops.console.pkg.log', 'drops.console.pkg.system', 'drops.console.test_lib']
IMPORT_CHECK = r"(?<![\w.])(?:drops)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DROPS_HELP = [
    "# drops - مكتبة drops للغة APL",
]

_DROPS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _drops_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DROPS_CONSTS:
        return DROPS_CONSTS[word]
    if word in DROPS_FUNCS:
        return DROPS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DROPS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DROPS_TOKEN.sub(_drops_replace, text)
