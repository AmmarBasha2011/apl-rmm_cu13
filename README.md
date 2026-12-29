Last updated: 2026-12-07

# مكتبة rmm_cu13 للغة APL

مكتبة rmm للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rmm`.

## التثبيت

```
عمار مكتبة تحميل rmm_cu13
```

أو من داخل مشروعك:

```apl
استورد rmm
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rmm`، فلازم تكون متسطبة:

```
pip install rmm-cu13
```

## الكلمات اللي بتضيفها

**45 عنصراً عربياً** (الدوال: 42، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رم_إحصاءات_إحصاءات` | `rmm.statistics.Statistics` | دالة |
| `رم_إحصاءات_إحصاءات_2` | `rmm.statistics.statistics` | دالة |
| `رم_إحصاءات_اسحب_إحصاءات` | `rmm.statistics.pop_statistics` | دالة |
| `رم_إحصاءات_بروفيلير` | `rmm.statistics.profiler` | دالة |
| `رم_إحصاءات_بروفيلير_ريكوردس` | `rmm.statistics.ProfilerRecords` | دالة |
| `رم_إحصاءات_بروفيلير_ريكوردس_أضف` | `rmm.statistics.ProfilerRecords.add` | دالة |
| `رم_إحصاءات_بروفيلير_ريكوردس_ريبورت` | `rmm.statistics.ProfilerRecords.report` | دالة |
| `رم_إحصاءات_بروفيلير_كونتيكست` | `rmm.statistics.ProfilerContext` | دالة |
| `رم_إحصاءات_بوش_إحصاءات` | `rmm.statistics.push_statistics` | دالة |
| `رم_إحصاءات_جلب_إحصاءات` | `rmm.statistics.get_statistics` | دالة |
| `رم_إحصاءات_ينابل_إحصاءات` | `rmm.statistics.enable_statistics` | دالة |
| `رم_الوكاتورس_كوبي_رم_كوبي_الوكاتور` | `rmm.allocators.cupy.rmm_cupy_allocator` | دالة |
| `رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير` | `rmm.allocators.numba.RMMNumbaManager` | دالة |
| `رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_جلب_ميموري_معلومات` | `rmm.allocators.numba.RMMNumbaManager.get_memory_info` | دالة |
| `رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_جلب_يبك_هاندل` | `rmm.allocators.numba.RMMNumbaManager.get_ipc_handle` | دالة |
| `رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_ميمالوك` | `rmm.allocators.numba.RMMNumbaManager.memalloc` | دالة |
| `رم_الوكاتورس_نومبا_RMM_نومبا_ماناجير_ينيتياليز` | `rmm.allocators.numba.RMMNumbaManager.initialize` | دالة |
| `رم_بيليبرم_تدفق_تدفق` | `rmm.pylibrmm.stream.Stream` | دالة |
| `رم_بيليبرم_تدفق_تدفق_سينتشرونيز` | `rmm.pylibrmm.stream.Stream.synchronize` | دالة |
| `رم_بيليبرم_تدفق_تدفق_هل_افتراضي` | `rmm.pylibrmm.stream.Stream.is_default` | دالة |
| `رم_بيليبرم_تدفق_كودا_تدفق_أعلام` | `rmm.pylibrmm.stream.CudaStreamFlags` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير` | `rmm.pylibrmm.device_buffer.DeviceBuffer` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_إلى_ديفيك` | `rmm.pylibrmm.device_buffer.DeviceBuffer.to_device` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ` | `rmm.pylibrmm.device_buffer.DeviceBuffer.copy` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ_إلى_هوست` | `rmm.pylibrmm.device_buffer.DeviceBuffer.copy_to_host` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ_فروم_ديفيك` | `rmm.pylibrmm.device_buffer.DeviceBuffer.copy_from_device` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_انسخ_فروم_هوست` | `rmm.pylibrmm.device_buffer.DeviceBuffer.copy_from_host` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_بريفيتش` | `rmm.pylibrmm.device_buffer.DeviceBuffer.prefetch` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_توبيتيس` | `rmm.pylibrmm.device_buffer.DeviceBuffer.tobytes` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_ريسيرف` | `rmm.pylibrmm.device_buffer.DeviceBuffer.reserve` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_ريسيز` | `rmm.pylibrmm.device_buffer.DeviceBuffer.resize` | دالة |
| `رم_بيليبرم_ديفيك_بوفير_ديفيك_بوفير_كاباسيتي` | `rmm.pylibrmm.device_buffer.DeviceBuffer.capacity` | دالة |
| `رم_بيليبرم_كودا_تدفق_بول_كودا_تدفق_بول` | `rmm.pylibrmm.cuda_stream_pool.CudaStreamPool` | دالة |
| `رم_بيليبرم_كودا_تدفق_بول_كودا_تدفق_بول_جلب_بول_حجم` | `rmm.pylibrmm.cuda_stream_pool.CudaStreamPool.get_pool_size` | دالة |
| `رم_بيليبرم_كودا_تدفق_بول_كودا_تدفق_بول_جلب_تدفق` | `rmm.pylibrmm.cuda_stream_pool.CudaStreamPool.get_stream` | دالة |
| `رم_بيليبرم_ميموري_ريساورك_يكسبيريمينتال_كودا_اسينك_ماناجيد_ميموري_ريساورك` | `rmm.pylibrmm.memory_resource.experimental.CudaAsyncManagedMemoryResource` | دالة |
| `رم_بيليبرم_ميموري_ريساورك_يكسبيريمينتال_كودا_اسينك_ماناجيد_ميموري_ريساورك_بول_هاندل` | `rmm.pylibrmm.memory_resource.experimental.CudaAsyncManagedMemoryResource.pool_handle` | دالة |
| `رم_رم_RMM_خطأ` | `rmm.rmm.RMMError` | دالة |
| `رم_رم_ريجيستير_رينيتياليز_هوك` | `rmm.rmm.register_reinitialize_hook` | دالة |
| `رم_رم_رينيتياليز` | `rmm.rmm.reinitialize` | دالة |
| `رم_رم_هل_ينيتياليزيد` | `rmm.rmm.is_initialized` | دالة |
| `رم_رم_ونريجيستير_رينيتياليز_هوك` | `rmm.rmm.unregister_reinitialize_hook` | دالة |
| `رم_إحصاءات_TYPE_تشيكينج` | `rmm.statistics.TYPE_CHECKING` | ثابت |
| `رم_بيليبرم_تدفق_كودا_تدفق_أعلام_NON_بلوكينج` | `rmm.pylibrmm.stream.CudaStreamFlags.NON_BLOCKING` | ثابت |
| `رم_بيليبرم_تدفق_كودا_تدفق_أعلام_SYNC_افتراضي` | `rmm.pylibrmm.stream.CudaStreamFlags.SYNC_DEFAULT` | ثابت |
