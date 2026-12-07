"""مولّد تلقائياً — مكتبة rmm_cu13 لـ APL.

مكتبة rmm للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rmm، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RMM_CU13_FUNCS = {
    "رم_إحصاءات_إحصاءات": "rmm.statistics.Statistics",
    "رم_إحصاءات_إحصاءات_2": "rmm.statistics.statistics",
    "رم_إحصاءات_اسحب_إحصاءات": "rmm.statistics.pop_statistics",
    "رم_إحصاءات_بروفيلير": "rmm.statistics.profiler",
    "رم_إحصاءات_بروفيلير_ريكوردس": "rmm.statistics.ProfilerRecords",
    "رم_إحصاءات_بروفيلير_ريكوردس_أضف": "rmm.statistics.ProfilerRecords.add",
    "رم_إحصاءات_بروفيلير_ريكوردس_ريبورت": "rmm.statistics.ProfilerRecords.report",
    "رم_إحصاءات_بروفيلير_كونتيكست": "rmm.statistics.ProfilerContext",
    "رم_إحصاءات_بوش_إحصاءات": "rmm.statistics.push_statistics",
    "رم_إحصاءات_جلب_إحصاءات": "rmm.statistics.get_statistics",
    "رم_إحصاءات_ينابل_إحصاءات": "rmm.statistics.enable_statistics",
    "رم_الوكاتورس_كوبي_رم_كوبي_الوكاتور": "rmm.allocators.cupy.rmm_cupy_allocator",
    "رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير": "rmm.allocators.numba.RMMNumbaManager",
    "رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_جلب_ميموري_معلومات": "rmm.allocators.numba.RMMNumbaManager.get_memory_info",
    "رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_جلب_يبك_هاندل": "rmm.allocators.numba.RMMNumbaManager.get_ipc_handle",
    "رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_ميمالوك": "rmm.allocators.numba.RMMNumbaManager.memalloc",
    "رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_ينيتياليز": "rmm.allocators.numba.RMMNumbaManager.initialize",
    "رم_بيليبرم_تدفق_تدفق": "rmm.pylibrmm.stream.Stream",
    "رم_بيليبرم_تدفق_تدفق_سينتشرونيز": "rmm.pylibrmm.stream.Stream.synchronize",
    "رم_بيليبرم_تدفق_تدفق_هل_افتراضي": "rmm.pylibrmm.stream.Stream.is_default",
    "رم_بيليبرم_تدفق_كودا_تدفق_أعلام": "rmm.pylibrmm.stream.CudaStreamFlags",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير": "rmm.pylibrmm.device_buffer.DeviceBuffer",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_إلى_ديفيك": "rmm.pylibrmm.device_buffer.DeviceBuffer.to_device",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ": "rmm.pylibrmm.device_buffer.DeviceBuffer.copy",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ_إلى_هوست": "rmm.pylibrmm.device_buffer.DeviceBuffer.copy_to_host",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ_فروم_ديفيك": "rmm.pylibrmm.device_buffer.DeviceBuffer.copy_from_device",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ_فروم_هوست": "rmm.pylibrmm.device_buffer.DeviceBuffer.copy_from_host",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_بريفيتش": "rmm.pylibrmm.device_buffer.DeviceBuffer.prefetch",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_توبيتيس": "rmm.pylibrmm.device_buffer.DeviceBuffer.tobytes",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_ريسيرف": "rmm.pylibrmm.device_buffer.DeviceBuffer.reserve",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_ريسيز": "rmm.pylibrmm.device_buffer.DeviceBuffer.resize",
    "رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_كاباسيتي": "rmm.pylibrmm.device_buffer.DeviceBuffer.capacity",
    "رم_بيليبرم_كودا_تدفق_بول_كودا_تدفق_بول": "rmm.pylibrmm.cuda_stream_pool.CudaStreamPool",
    "رم_بيليبرم_كودا_تدفق_بول_كودا_تدفق_بول_جلب_بول_حجم": "rmm.pylibrmm.cuda_stream_pool.CudaStreamPool.get_pool_size",
    "رم_بيليبرم_كودا_تدفق_بول_كودا_تدفق_بول_جلب_تدفق": "rmm.pylibrmm.cuda_stream_pool.CudaStreamPool.get_stream",
    "رم_بيليبرم_ميموري_ريساورك_يكسبيريمينتال_كودا_اسينك_ماناجيد_ميموري_ريساورك": "rmm.pylibrmm.memory_resource.experimental.CudaAsyncManagedMemoryResource",
    "رم_بيليبرم_ميموري_ريساورك_يكسبيريمينتال_كودا_اسينك_ماناجيد_ميموري_ريساورك_بول_هاندل": "rmm.pylibrmm.memory_resource.experimental.CudaAsyncManagedMemoryResource.pool_handle",
    "رم_رم_RMM_خطأ": "rmm.rmm.RMMError",
    "رم_رم_ريجيستير_رينيتياليز_هوك": "rmm.rmm.register_reinitialize_hook",
    "رم_رم_رينيتياليز": "rmm.rmm.reinitialize",
    "رم_رم_هل_ينيتياليزيد": "rmm.rmm.is_initialized",
    "رم_رم_ونريجيستير_رينيتياليز_هوك": "rmm.rmm.unregister_reinitialize_hook",
}

RMM_CU13_CONSTS = {
    "رم_إحصاءات_TYPE_تشيكينج": "rmm.statistics.TYPE_CHECKING",
    "رم_بيليبرم_تدفق_كودا_تدفق_أعلام_NON_بلوكينج": "rmm.pylibrmm.stream.CudaStreamFlags.NON_BLOCKING",
    "رم_بيليبرم_تدفق_كودا_تدفق_أعلام_SYNC_افتراضي": "rmm.pylibrmm.stream.CudaStreamFlags.SYNC_DEFAULT",
}

IMPORT_MODULES = ['rmm', 'rmm.allocators.cupy', 'rmm.allocators.numba', 'rmm.pylibrmm.cuda_stream_pool', 'rmm.pylibrmm.device_buffer', 'rmm.pylibrmm.memory_resource.experimental', 'rmm.pylibrmm.stream', 'rmm.rmm', 'rmm.statistics']
IMPORT_CHECK = r"(?<![\w.])(?:rmm)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RMM_CU13_HELP = [
    "# rmm_cu13 - مكتبة rmm للغة APL",
]

_RMM_CU13_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rmm_cu13_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RMM_CU13_CONSTS:
        return RMM_CU13_CONSTS[word]
    if word in RMM_CU13_FUNCS:
        return RMM_CU13_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RMM_CU13_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RMM_CU13_TOKEN.sub(_rmm_cu13_replace, text)
