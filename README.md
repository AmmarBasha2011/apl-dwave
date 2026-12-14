# مكتبة dwave للغة APL

مكتبة dwave للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dwave`.

## التثبيت

```
عمار مكتبة تحميل dwave
```

أو من داخل مشروعك:

```apl
استورد dwave
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dwave`، فلازم تكون متسطبة:

```
pip install dwave-optimization
```

## الكلمات اللي بتضيفها

**199 عنصراً عربياً** (الدوال: 199، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دواف_وبتيميزاتيون_جلب_تضمين` | `dwave.optimization.get_include` | دالة |
| `دواف_وبتيميزاتيون_جلب_ليبراري` | `dwave.optimization.get_library` | دالة |
| `دواف_وبتيميزاتيون_جلب_ليبراري_دير` | `dwave.optimization.get_library_dir` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_بريديكت` | `dwave.optimization.generators.predict` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_بين_باكينج` | `dwave.optimization.generators.bin_packing` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_ترافيلينج_ساليسبيرسون` | `dwave.optimization.generators.traveling_salesperson` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_جوب_شوب_ستشيدولينج` | `dwave.optimization.generators.job_shop_scheduling` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_فلو_شوب_ستشيدولينج` | `dwave.optimization.generators.flow_shop_scheduling` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_كاباسيتاتيد_فيهيكل_راوتينج` | `dwave.optimization.generators.capacitated_vehicle_routing` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_كاباسيتاتيد_فيهيكل_راوتينج_ويث_وقت_نوافذ` | `dwave.optimization.generators.capacitated_vehicle_routing_with_time_windows` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_كنابساك` | `dwave.optimization.generators.knapsack` | دالة |
| `دواف_وبتيميزاتيون_جينيراتورس_كوادراتيك_اسيجنمينت` | `dwave.optimization.generators.quadratic_assignment` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس` | `dwave.optimization.states.States` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_إلى_ملف` | `dwave.optimization.states.States.to_file` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_امسح` | `dwave.optimization.states.States.clear` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_حجم` | `dwave.optimization.states.States.size` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ريسولف` | `dwave.optimization.states.States.resolve` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ريسيز` | `dwave.optimization.states.States.resize` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_فروم_فوتور` | `dwave.optimization.states.States.from_future` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_فروم_ملف` | `dwave.optimization.states.States.from_file` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ينتو_ملف` | `dwave.optimization.states.States.into_file` | دالة |
| `دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ينيتياليز` | `dwave.optimization.states.States.initialize` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل` | `dwave.optimization.symbols.numbers.BinaryVariable` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_ضبط_حالة` | `dwave.optimization.symbols.numbers.BinaryVariable.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_لوير_باوند` | `dwave.optimization.symbols.numbers.BinaryVariable.lower_bound` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_مجموع_كونسترينتس` | `dwave.optimization.symbols.numbers.BinaryVariable.sum_constraints` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_وبير_باوند` | `dwave.optimization.symbols.numbers.BinaryVariable.upper_bound` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل` | `dwave.optimization.symbols.numbers.IntegerVariable` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_ضبط_حالة` | `dwave.optimization.symbols.numbers.IntegerVariable.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_لوير_باوند` | `dwave.optimization.symbols.numbers.IntegerVariable.lower_bound` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_مجموع_كونسترينتس` | `dwave.optimization.symbols.numbers.IntegerVariable.sum_constraints` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_وبير_باوند` | `dwave.optimization.symbols.numbers.IntegerVariable.upper_bound` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_إحصاءات_متوسط` | `dwave.optimization.symbols.statistics.Mean` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_أضف` | `dwave.optimization.symbols.binaryop.Add` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_اند` | `dwave.optimization.symbols.binaryop.And` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ديفيد` | `dwave.optimization.symbols.binaryop.Divide` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ساف_ديفيد` | `dwave.optimization.symbols.binaryop.SafeDivide` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_سوبتراكت` | `dwave.optimization.symbols.binaryop.Subtract` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_كسور` | `dwave.optimization.symbols.binaryop.Xor` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ليس_يكوال` | `dwave.optimization.symbols.binaryop.LessEqual` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ماكسيموم` | `dwave.optimization.symbols.binaryop.Maximum` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_مودولوس` | `dwave.optimization.symbols.binaryop.Modulus` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_مولتيبلي` | `dwave.optimization.symbols.binaryop.Multiply` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_مينيموم` | `dwave.optimization.symbols.binaryop.Minimum` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ور` | `dwave.optimization.symbols.binaryop.Or` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_بيناريوب_يكوال` | `dwave.optimization.symbols.binaryop.Equal` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_راكم_اضمم_راكم_اضمم` | `dwave.optimization.symbols.accumulate_zip.AccumulateZip` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_راكم_اضمم_راكم_اضمم_ينيتيال` | `dwave.optimization.symbols.accumulate_zip.AccumulateZip.initial` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ريدوك_أدنى` | `dwave.optimization.symbols.reduce.Min` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ريدوك_أقصى` | `dwave.optimization.symbols.reduce.Max` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ريدوك_أي` | `dwave.optimization.symbols.reduce.Any` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ريدوك_برود` | `dwave.optimization.symbols.reduce.Prod` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ريدوك_كل` | `dwave.optimization.symbols.reduce.All` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ريدوك_مجموع` | `dwave.optimization.symbols.reduce.Sum` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_سورتينج_ارج_رتّب` | `dwave.optimization.symbols.sorting.ArgSort` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_سوفتماكس_سوفت_أقصى` | `dwave.optimization.symbols.softmax.SoftMax` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ضبط_راوتينيس_هل_ديسجوينت_كوفير` | `dwave.optimization.symbols.set_routines.IsDisjointCover` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ضبط_راوتينيس_هل_ين` | `dwave.optimization.symbols.set_routines.IsIn` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_فلو_وهير` | `dwave.optimization.symbols.flow.Where` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_فلو_يكستراكت` | `dwave.optimization.symbols.flow.Extract` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كريتيون_A_مدى` | `dwave.optimization.symbols.creation.ARange` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل` | `dwave.optimization.symbols.quadratic_model.QuadraticModel` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_جلب_كوادراتيك` | `dwave.optimization.symbols.quadratic_model.QuadraticModel.get_quadratic` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_جلب_لينير` | `dwave.optimization.symbols.quadratic_model.QuadraticModel.get_linear` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_نوم_فاريابليس` | `dwave.optimization.symbols.quadratic_model.QuadraticModel.num_variables` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_نوم_ينتيراكتيونس` | `dwave.optimization.symbols.quadratic_model.QuadraticModel.num_interactions` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_سيتس` | `dwave.optimization.symbols.collections.DisjointBitSets` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_سيتس_ضبط_حالة` | `dwave.optimization.symbols.collections.DisjointBitSets.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_سيتس_نوم_ديسجوينت_سيتس` | `dwave.optimization.symbols.collections.DisjointBitSets.num_disjoint_sets` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_ضبط` | `dwave.optimization.symbols.collections.DisjointBitSet` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_ضبط_ضبط_فهرس` | `dwave.optimization.symbols.collections.DisjointBitSet.set_index` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_قائمة` | `dwave.optimization.symbols.collections.DisjointList` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_قائمة_قائمة_فهرس` | `dwave.optimization.symbols.collections.DisjointList.list_index` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس` | `dwave.optimization.symbols.collections.DisjointLists` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس_بريماري_ضبط_حجم` | `dwave.optimization.symbols.collections.DisjointLists.primary_set_size` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس_ضبط_حالة` | `dwave.optimization.symbols.collections.DisjointLists.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس_نوم_ديسجوينت_ليستس` | `dwave.optimization.symbols.collections.DisjointLists.num_disjoint_lists` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ضبط_فاريابل` | `dwave.optimization.symbols.collections.SetVariable` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ضبط_فاريابل_ضبط_حالة` | `dwave.optimization.symbols.collections.SetVariable.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_قائمة_فاريابل` | `dwave.optimization.symbols.collections.ListVariable` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_قائمة_فاريابل_ضبط_حالة` | `dwave.optimization.symbols.collections.ListVariable.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كونستانتس_كونستانت` | `dwave.optimization.symbols.constants.Constant` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_كونستانتس_كونستانت_حالة` | `dwave.optimization.symbols.constants.Constant.state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام` | `dwave.optimization.symbols.lp.LinearProgram` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_حالة` | `dwave.optimization.symbols.lp.LinearProgram.state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_سولوتيون` | `dwave.optimization.symbols.lp.LinearProgramSolution` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_فيسيبل` | `dwave.optimization.symbols.lp.LinearProgram.feasible` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_فيسيبل_2` | `dwave.optimization.symbols.lp.LinearProgramFeasible` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_وبجيكتيف_قيمة` | `dwave.optimization.symbols.lp.LinearProgram.objective_value` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_وبجيكتيف_قيمة_2` | `dwave.optimization.symbols.lp.LinearProgramObjectiveValue` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لينير_الجيبرا_ماتريكس_مولتيبلي` | `dwave.optimization.symbols.linear_algebra.MatrixMultiply` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_لينير_الجيبرا_ماتريكس_مولتيبلي_يمبليمينتاتيون` | `dwave.optimization.symbols.linear_algebra.MatrixMultiply.implementation` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_انسخ` | `dwave.optimization.symbols.manipulation.Copy` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_بدّل` | `dwave.optimization.symbols.manipulation.Transpose` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_برودكاست_إلى` | `dwave.optimization.symbols.manipulation.BroadcastTo` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_برودكاست_إلى_حالة_حجم` | `dwave.optimization.symbols.manipulation.BroadcastTo.state_size` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_بوت` | `dwave.optimization.symbols.manipulation.Put` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_حجم` | `dwave.optimization.symbols.manipulation.Size` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_رول` | `dwave.optimization.symbols.manipulation.Roll` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_ريسيز` | `dwave.optimization.symbols.manipulation.Resize` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_ريشاب` | `dwave.optimization.symbols.manipulation.Reshape` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_كونكاتينات` | `dwave.optimization.symbols.manipulation.Concatenate` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_كونكاتينات_اكسيس` | `dwave.optimization.symbols.manipulation.Concatenate.axis` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_أضف` | `dwave.optimization.symbols.naryop.NaryAdd` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_ماكسيموم` | `dwave.optimization.symbols.naryop.NaryMaximum` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_مولتيبلي` | `dwave.optimization.symbols.naryop.NaryMultiply` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_مينيموم` | `dwave.optimization.symbols.naryop.NaryMinimum` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_ابسولوت` | `dwave.optimization.symbols.unaryop.Absolute` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_تانه` | `dwave.optimization.symbols.unaryop.Tanh` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_رينت` | `dwave.optimization.symbols.unaryop.Rint` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_سجل` | `dwave.optimization.symbols.unaryop.Log` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_سكوار` | `dwave.optimization.symbols.unaryop.Square` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_سكوار_روت` | `dwave.optimization.symbols.unaryop.SquareRoot` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_سين` | `dwave.optimization.symbols.unaryop.Sin` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_كوس` | `dwave.optimization.symbols.unaryop.Cos` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_لوجيكال` | `dwave.optimization.symbols.unaryop.Logical` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_نوت` | `dwave.optimization.symbols.unaryop.Not` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_نيجاتيف` | `dwave.optimization.symbols.unaryop.Negative` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_يكسب` | `dwave.optimization.symbols.unaryop.Exp` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_وناريوب_يكسبيت` | `dwave.optimization.symbols.unaryop.Expit` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت` | `dwave.optimization.symbols.inputs.Input` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_ضبط_حالة` | `dwave.optimization.symbols.inputs.Input.set_state` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_لوير_باوند` | `dwave.optimization.symbols.inputs.Input.lower_bound` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_وبير_باوند` | `dwave.optimization.symbols.inputs.Input.upper_bound` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_ينتيجرال` | `dwave.optimization.symbols.inputs.Input.integral` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينتيربولاتيون_B_سبلين` | `dwave.optimization.symbols.interpolation.BSpline` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينديكسينج_ادفانسيد_ينديكسينج` | `dwave.optimization.symbols.indexing.AdvancedIndexing` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينديكسينج_باسيك_ينديكسينج` | `dwave.optimization.symbols.indexing.BasicIndexing` | دالة |
| `دواف_وبتيميزاتيون_سيمبولس_ينديكسينج_بيرموتاتيون` | `dwave.optimization.symbols.indexing.Permutation` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة` | `dwave.optimization.mathematical.LPResult` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة_سوكسيس` | `dwave.optimization.mathematical.LPResult.success` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة_فون` | `dwave.optimization.mathematical.LPResult.fun` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة_كس` | `dwave.optimization.mathematical.LPResult.x` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_أضف` | `dwave.optimization.mathematical.add` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_اتليست_1_د` | `dwave.optimization.mathematical.atleast_1d` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_اتليست_2_د` | `dwave.optimization.mathematical.atleast_2d` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ارانج` | `dwave.optimization.mathematical.arange` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ارجسورت` | `dwave.optimization.mathematical.argsort` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_اس_اري_سيمبولس` | `dwave.optimization.mathematical.as_array_symbols` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_بدّل` | `dwave.optimization.mathematical.transpose` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_برودكاست_إلى` | `dwave.optimization.mathematical.broadcast_to` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_برودكاست_سيمبولس` | `dwave.optimization.mathematical.broadcast_symbols` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_برودكاست_شابيس` | `dwave.optimization.mathematical.broadcast_shapes` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_بسبلين` | `dwave.optimization.mathematical.bspline` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_بوت` | `dwave.optimization.mathematical.put` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_تانه` | `dwave.optimization.mathematical.tanh` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ديفيد` | `dwave.optimization.mathematical.divide` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_رول` | `dwave.optimization.mathematical.roll` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ريسيز` | `dwave.optimization.mathematical.resize` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_رينت` | `dwave.optimization.mathematical.rint` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ساف_ديفيد` | `dwave.optimization.mathematical.safe_divide` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ستاك` | `dwave.optimization.mathematical.stack` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_سجل` | `dwave.optimization.mathematical.log` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_سقرت` | `dwave.optimization.mathematical.sqrt` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_سوبتراكت` | `dwave.optimization.mathematical.subtract` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_سوفتماكس` | `dwave.optimization.mathematical.softmax` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_سين` | `dwave.optimization.mathematical.sin` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ضرب_مصفوفات` | `dwave.optimization.mathematical.matmul` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_فستاك` | `dwave.optimization.mathematical.vstack` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_كوس` | `dwave.optimization.mathematical.cos` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_كونكاتينات` | `dwave.optimization.mathematical.concatenate` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال` | `dwave.optimization.mathematical.logical` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_اند` | `dwave.optimization.mathematical.logical_and` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_كسور` | `dwave.optimization.mathematical.logical_xor` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_نوت` | `dwave.optimization.mathematical.logical_not` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_ور` | `dwave.optimization.mathematical.logical_or` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ليس_يكوال` | `dwave.optimization.mathematical.less_equal` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_لينبروج` | `dwave.optimization.mathematical.linprog` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_ماكسيموم` | `dwave.optimization.mathematical.maximum` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_متوسط` | `dwave.optimization.mathematical.mean` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_مود` | `dwave.optimization.mathematical.mod` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_مولتيبلي` | `dwave.optimization.mathematical.multiply` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_مينيموم` | `dwave.optimization.mathematical.minimum` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_هستاك` | `dwave.optimization.mathematical.hstack` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_هل_ديسجوينت_كوفير` | `dwave.optimization.mathematical.is_disjoint_cover` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_وهير` | `dwave.optimization.mathematical.where` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_يسين` | `dwave.optimization.mathematical.isin` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_يكسب` | `dwave.optimization.mathematical.exp` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_يكسبيت` | `dwave.optimization.mathematical.expit` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_يكستراكت` | `dwave.optimization.mathematical.extract` | دالة |
| `دواف_وبتيميزاتيون_ماثيماتيكال_يكوال` | `dwave.optimization.mathematical.equal` | دالة |
| `دواف_وبتيميزاتيون_موديل_لوكيد` | `dwave.optimization.model.locked` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل` | `dwave.optimization.model.Model` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_إلى_ملف` | `dwave.optimization.model.Model.to_file` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_إلى_نيتوركس` | `dwave.optimization.model.Model.to_networkx` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_بيناري` | `dwave.optimization.model.Model.binary` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ديسجوينت_بيت_سيتس` | `dwave.optimization.model.Model.disjoint_bit_sets` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ديسجوينت_ليستس` | `dwave.optimization.model.Model.disjoint_lists` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ديسجوينت_ليستس_سيمبول` | `dwave.optimization.model.Model.disjoint_lists_symbol` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ضبط` | `dwave.optimization.model.Model.set` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_فيسيبل` | `dwave.optimization.model.Model.feasible` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_قائمة` | `dwave.optimization.model.Model.list` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_قفل` | `dwave.optimization.model.Model.lock` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_كوادراتيك_موديل` | `dwave.optimization.model.Model.quadratic_model` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_كونستانت` | `dwave.optimization.model.Model.constant` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_مينيميز` | `dwave.optimization.model.Model.minimize` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ونلوك` | `dwave.optimization.model.Model.unlock` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ينبوت` | `dwave.optimization.model.Model.input` | دالة |
| `دواف_وبتيميزاتيون_موديل_موديل_ينتيجير` | `dwave.optimization.model.Model.integer` | دالة |
