"""مولّد تلقائياً — مكتبة dwave لـ APL.

مكتبة dwave للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dwave، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DWAVE_FUNCS = {
    "دواف_وبتيميزاتيون_جلب_تضمين": "dwave.optimization.get_include",
    "دواف_وبتيميزاتيون_جلب_ليبراري": "dwave.optimization.get_library",
    "دواف_وبتيميزاتيون_جلب_ليبراري_دير": "dwave.optimization.get_library_dir",
    "دواف_وبتيميزاتيون_جينيراتورس_بريديكت": "dwave.optimization.generators.predict",
    "دواف_وبتيميزاتيون_جينيراتورس_بين_باكينج": "dwave.optimization.generators.bin_packing",
    "دواف_وبتيميزاتيون_جينيراتورس_ترافيلينج_ساليسبيرسون": "dwave.optimization.generators.traveling_salesperson",
    "دواف_وبتيميزاتيون_جينيراتورس_جوب_شوب_ستشيدولينج": "dwave.optimization.generators.job_shop_scheduling",
    "دواف_وبتيميزاتيون_جينيراتورس_فلو_شوب_ستشيدولينج": "dwave.optimization.generators.flow_shop_scheduling",
    "دواف_وبتيميزاتيون_جينيراتورس_كاباسيتاتيد_فيهيكل_راوتينج": "dwave.optimization.generators.capacitated_vehicle_routing",
    "دواف_وبتيميزاتيون_جينيراتورس_كاباسيتاتيد_فيهيكل_راوتينج_ويث_وقت_نوافذ": "dwave.optimization.generators.capacitated_vehicle_routing_with_time_windows",
    "دواف_وبتيميزاتيون_جينيراتورس_كنابساك": "dwave.optimization.generators.knapsack",
    "دواف_وبتيميزاتيون_جينيراتورس_كوادراتيك_اسيجنمينت": "dwave.optimization.generators.quadratic_assignment",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس": "dwave.optimization.states.States",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_إلى_ملف": "dwave.optimization.states.States.to_file",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_امسح": "dwave.optimization.states.States.clear",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_حجم": "dwave.optimization.states.States.size",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ريسولف": "dwave.optimization.states.States.resolve",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ريسيز": "dwave.optimization.states.States.resize",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_فروم_فوتور": "dwave.optimization.states.States.from_future",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_فروم_ملف": "dwave.optimization.states.States.from_file",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ينتو_ملف": "dwave.optimization.states.States.into_file",
    "دواف_وبتيميزاتيون_ستاتيس_ستاتيس_ينيتياليز": "dwave.optimization.states.States.initialize",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل": "dwave.optimization.symbols.numbers.BinaryVariable",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_ضبط_حالة": "dwave.optimization.symbols.numbers.BinaryVariable.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_لوير_باوند": "dwave.optimization.symbols.numbers.BinaryVariable.lower_bound",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_مجموع_كونسترينتس": "dwave.optimization.symbols.numbers.BinaryVariable.sum_constraints",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_بيناري_فاريابل_وبير_باوند": "dwave.optimization.symbols.numbers.BinaryVariable.upper_bound",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل": "dwave.optimization.symbols.numbers.IntegerVariable",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_ضبط_حالة": "dwave.optimization.symbols.numbers.IntegerVariable.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_لوير_باوند": "dwave.optimization.symbols.numbers.IntegerVariable.lower_bound",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_مجموع_كونسترينتس": "dwave.optimization.symbols.numbers.IntegerVariable.sum_constraints",
    "دواف_وبتيميزاتيون_سيمبولس_أرقام_ينتيجير_فاريابل_وبير_باوند": "dwave.optimization.symbols.numbers.IntegerVariable.upper_bound",
    "دواف_وبتيميزاتيون_سيمبولس_إحصاءات_متوسط": "dwave.optimization.symbols.statistics.Mean",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_أضف": "dwave.optimization.symbols.binaryop.Add",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_اند": "dwave.optimization.symbols.binaryop.And",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ديفيد": "dwave.optimization.symbols.binaryop.Divide",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ساف_ديفيد": "dwave.optimization.symbols.binaryop.SafeDivide",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_سوبتراكت": "dwave.optimization.symbols.binaryop.Subtract",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_كسور": "dwave.optimization.symbols.binaryop.Xor",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ليس_يكوال": "dwave.optimization.symbols.binaryop.LessEqual",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ماكسيموم": "dwave.optimization.symbols.binaryop.Maximum",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_مودولوس": "dwave.optimization.symbols.binaryop.Modulus",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_مولتيبلي": "dwave.optimization.symbols.binaryop.Multiply",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_مينيموم": "dwave.optimization.symbols.binaryop.Minimum",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_ور": "dwave.optimization.symbols.binaryop.Or",
    "دواف_وبتيميزاتيون_سيمبولس_بيناريوب_يكوال": "dwave.optimization.symbols.binaryop.Equal",
    "دواف_وبتيميزاتيون_سيمبولس_راكم_اضمم_راكم_اضمم": "dwave.optimization.symbols.accumulate_zip.AccumulateZip",
    "دواف_وبتيميزاتيون_سيمبولس_راكم_اضمم_راكم_اضمم_ينيتيال": "dwave.optimization.symbols.accumulate_zip.AccumulateZip.initial",
    "دواف_وبتيميزاتيون_سيمبولس_ريدوك_أدنى": "dwave.optimization.symbols.reduce.Min",
    "دواف_وبتيميزاتيون_سيمبولس_ريدوك_أقصى": "dwave.optimization.symbols.reduce.Max",
    "دواف_وبتيميزاتيون_سيمبولس_ريدوك_أي": "dwave.optimization.symbols.reduce.Any",
    "دواف_وبتيميزاتيون_سيمبولس_ريدوك_برود": "dwave.optimization.symbols.reduce.Prod",
    "دواف_وبتيميزاتيون_سيمبولس_ريدوك_كل": "dwave.optimization.symbols.reduce.All",
    "دواف_وبتيميزاتيون_سيمبولس_ريدوك_مجموع": "dwave.optimization.symbols.reduce.Sum",
    "دواف_وبتيميزاتيون_سيمبولس_سورتينج_ارج_رتّب": "dwave.optimization.symbols.sorting.ArgSort",
    "دواف_وبتيميزاتيون_سيمبولس_سوفتماكس_سوفت_أقصى": "dwave.optimization.symbols.softmax.SoftMax",
    "دواف_وبتيميزاتيون_سيمبولس_ضبط_راوتينيس_هل_ديسجوينت_كوفير": "dwave.optimization.symbols.set_routines.IsDisjointCover",
    "دواف_وبتيميزاتيون_سيمبولس_ضبط_راوتينيس_هل_ين": "dwave.optimization.symbols.set_routines.IsIn",
    "دواف_وبتيميزاتيون_سيمبولس_فلو_وهير": "dwave.optimization.symbols.flow.Where",
    "دواف_وبتيميزاتيون_سيمبولس_فلو_يكستراكت": "dwave.optimization.symbols.flow.Extract",
    "دواف_وبتيميزاتيون_سيمبولس_كريتيون_A_مدى": "dwave.optimization.symbols.creation.ARange",
    "دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل": "dwave.optimization.symbols.quadratic_model.QuadraticModel",
    "دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_جلب_كوادراتيك": "dwave.optimization.symbols.quadratic_model.QuadraticModel.get_quadratic",
    "دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_جلب_لينير": "dwave.optimization.symbols.quadratic_model.QuadraticModel.get_linear",
    "دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_نوم_فاريابليس": "dwave.optimization.symbols.quadratic_model.QuadraticModel.num_variables",
    "دواف_وبتيميزاتيون_سيمبولس_كوادراتيك_موديل_كوادراتيك_موديل_نوم_ينتيراكتيونس": "dwave.optimization.symbols.quadratic_model.QuadraticModel.num_interactions",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_سيتس": "dwave.optimization.symbols.collections.DisjointBitSets",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_سيتس_ضبط_حالة": "dwave.optimization.symbols.collections.DisjointBitSets.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_سيتس_نوم_ديسجوينت_سيتس": "dwave.optimization.symbols.collections.DisjointBitSets.num_disjoint_sets",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_ضبط": "dwave.optimization.symbols.collections.DisjointBitSet",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_بيت_ضبط_ضبط_فهرس": "dwave.optimization.symbols.collections.DisjointBitSet.set_index",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_قائمة": "dwave.optimization.symbols.collections.DisjointList",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_قائمة_قائمة_فهرس": "dwave.optimization.symbols.collections.DisjointList.list_index",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس": "dwave.optimization.symbols.collections.DisjointLists",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس_بريماري_ضبط_حجم": "dwave.optimization.symbols.collections.DisjointLists.primary_set_size",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس_ضبط_حالة": "dwave.optimization.symbols.collections.DisjointLists.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ديسجوينت_ليستس_نوم_ديسجوينت_ليستس": "dwave.optimization.symbols.collections.DisjointLists.num_disjoint_lists",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ضبط_فاريابل": "dwave.optimization.symbols.collections.SetVariable",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_ضبط_فاريابل_ضبط_حالة": "dwave.optimization.symbols.collections.SetVariable.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_قائمة_فاريابل": "dwave.optimization.symbols.collections.ListVariable",
    "دواف_وبتيميزاتيون_سيمبولس_كوليكتيونس_قائمة_فاريابل_ضبط_حالة": "dwave.optimization.symbols.collections.ListVariable.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_كونستانتس_كونستانت": "dwave.optimization.symbols.constants.Constant",
    "دواف_وبتيميزاتيون_سيمبولس_كونستانتس_كونستانت_حالة": "dwave.optimization.symbols.constants.Constant.state",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام": "dwave.optimization.symbols.lp.LinearProgram",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_حالة": "dwave.optimization.symbols.lp.LinearProgram.state",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_سولوتيون": "dwave.optimization.symbols.lp.LinearProgramSolution",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_فيسيبل": "dwave.optimization.symbols.lp.LinearProgram.feasible",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_فيسيبل_2": "dwave.optimization.symbols.lp.LinearProgramFeasible",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_وبجيكتيف_قيمة": "dwave.optimization.symbols.lp.LinearProgram.objective_value",
    "دواف_وبتيميزاتيون_سيمبولس_لب_لينير_بروجرام_وبجيكتيف_قيمة_2": "dwave.optimization.symbols.lp.LinearProgramObjectiveValue",
    "دواف_وبتيميزاتيون_سيمبولس_لينير_الجيبرا_ماتريكس_مولتيبلي": "dwave.optimization.symbols.linear_algebra.MatrixMultiply",
    "دواف_وبتيميزاتيون_سيمبولس_لينير_الجيبرا_ماتريكس_مولتيبلي_يمبليمينتاتيون": "dwave.optimization.symbols.linear_algebra.MatrixMultiply.implementation",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_انسخ": "dwave.optimization.symbols.manipulation.Copy",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_بدّل": "dwave.optimization.symbols.manipulation.Transpose",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_برودكاست_إلى": "dwave.optimization.symbols.manipulation.BroadcastTo",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_برودكاست_إلى_حالة_حجم": "dwave.optimization.symbols.manipulation.BroadcastTo.state_size",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_بوت": "dwave.optimization.symbols.manipulation.Put",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_حجم": "dwave.optimization.symbols.manipulation.Size",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_رول": "dwave.optimization.symbols.manipulation.Roll",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_ريسيز": "dwave.optimization.symbols.manipulation.Resize",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_ريشاب": "dwave.optimization.symbols.manipulation.Reshape",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_كونكاتينات": "dwave.optimization.symbols.manipulation.Concatenate",
    "دواف_وبتيميزاتيون_سيمبولس_مانيبولاتيون_كونكاتينات_اكسيس": "dwave.optimization.symbols.manipulation.Concatenate.axis",
    "دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_أضف": "dwave.optimization.symbols.naryop.NaryAdd",
    "دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_ماكسيموم": "dwave.optimization.symbols.naryop.NaryMaximum",
    "دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_مولتيبلي": "dwave.optimization.symbols.naryop.NaryMultiply",
    "دواف_وبتيميزاتيون_سيمبولس_ناريوب_ناري_مينيموم": "dwave.optimization.symbols.naryop.NaryMinimum",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_ابسولوت": "dwave.optimization.symbols.unaryop.Absolute",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_تانه": "dwave.optimization.symbols.unaryop.Tanh",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_رينت": "dwave.optimization.symbols.unaryop.Rint",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_سجل": "dwave.optimization.symbols.unaryop.Log",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_سكوار": "dwave.optimization.symbols.unaryop.Square",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_سكوار_روت": "dwave.optimization.symbols.unaryop.SquareRoot",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_سين": "dwave.optimization.symbols.unaryop.Sin",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_كوس": "dwave.optimization.symbols.unaryop.Cos",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_لوجيكال": "dwave.optimization.symbols.unaryop.Logical",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_نوت": "dwave.optimization.symbols.unaryop.Not",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_نيجاتيف": "dwave.optimization.symbols.unaryop.Negative",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_يكسب": "dwave.optimization.symbols.unaryop.Exp",
    "دواف_وبتيميزاتيون_سيمبولس_وناريوب_يكسبيت": "dwave.optimization.symbols.unaryop.Expit",
    "دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت": "dwave.optimization.symbols.inputs.Input",
    "دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_ضبط_حالة": "dwave.optimization.symbols.inputs.Input.set_state",
    "دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_لوير_باوند": "dwave.optimization.symbols.inputs.Input.lower_bound",
    "دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_وبير_باوند": "dwave.optimization.symbols.inputs.Input.upper_bound",
    "دواف_وبتيميزاتيون_سيمبولس_ينبوتس_ينبوت_ينتيجرال": "dwave.optimization.symbols.inputs.Input.integral",
    "دواف_وبتيميزاتيون_سيمبولس_ينتيربولاتيون_B_سبلين": "dwave.optimization.symbols.interpolation.BSpline",
    "دواف_وبتيميزاتيون_سيمبولس_ينديكسينج_ادفانسيد_ينديكسينج": "dwave.optimization.symbols.indexing.AdvancedIndexing",
    "دواف_وبتيميزاتيون_سيمبولس_ينديكسينج_باسيك_ينديكسينج": "dwave.optimization.symbols.indexing.BasicIndexing",
    "دواف_وبتيميزاتيون_سيمبولس_ينديكسينج_بيرموتاتيون": "dwave.optimization.symbols.indexing.Permutation",
    "دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة": "dwave.optimization.mathematical.LPResult",
    "دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة_سوكسيس": "dwave.optimization.mathematical.LPResult.success",
    "دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة_فون": "dwave.optimization.mathematical.LPResult.fun",
    "دواف_وبتيميزاتيون_ماثيماتيكال_LP_نتيجة_كس": "dwave.optimization.mathematical.LPResult.x",
    "دواف_وبتيميزاتيون_ماثيماتيكال_أضف": "dwave.optimization.mathematical.add",
    "دواف_وبتيميزاتيون_ماثيماتيكال_اتليست_1_د": "dwave.optimization.mathematical.atleast_1d",
    "دواف_وبتيميزاتيون_ماثيماتيكال_اتليست_2_د": "dwave.optimization.mathematical.atleast_2d",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ارانج": "dwave.optimization.mathematical.arange",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ارجسورت": "dwave.optimization.mathematical.argsort",
    "دواف_وبتيميزاتيون_ماثيماتيكال_اس_اري_سيمبولس": "dwave.optimization.mathematical.as_array_symbols",
    "دواف_وبتيميزاتيون_ماثيماتيكال_بدّل": "dwave.optimization.mathematical.transpose",
    "دواف_وبتيميزاتيون_ماثيماتيكال_برودكاست_إلى": "dwave.optimization.mathematical.broadcast_to",
    "دواف_وبتيميزاتيون_ماثيماتيكال_برودكاست_سيمبولس": "dwave.optimization.mathematical.broadcast_symbols",
    "دواف_وبتيميزاتيون_ماثيماتيكال_برودكاست_شابيس": "dwave.optimization.mathematical.broadcast_shapes",
    "دواف_وبتيميزاتيون_ماثيماتيكال_بسبلين": "dwave.optimization.mathematical.bspline",
    "دواف_وبتيميزاتيون_ماثيماتيكال_بوت": "dwave.optimization.mathematical.put",
    "دواف_وبتيميزاتيون_ماثيماتيكال_تانه": "dwave.optimization.mathematical.tanh",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ديفيد": "dwave.optimization.mathematical.divide",
    "دواف_وبتيميزاتيون_ماثيماتيكال_رول": "dwave.optimization.mathematical.roll",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ريسيز": "dwave.optimization.mathematical.resize",
    "دواف_وبتيميزاتيون_ماثيماتيكال_رينت": "dwave.optimization.mathematical.rint",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ساف_ديفيد": "dwave.optimization.mathematical.safe_divide",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ستاك": "dwave.optimization.mathematical.stack",
    "دواف_وبتيميزاتيون_ماثيماتيكال_سجل": "dwave.optimization.mathematical.log",
    "دواف_وبتيميزاتيون_ماثيماتيكال_سقرت": "dwave.optimization.mathematical.sqrt",
    "دواف_وبتيميزاتيون_ماثيماتيكال_سوبتراكت": "dwave.optimization.mathematical.subtract",
    "دواف_وبتيميزاتيون_ماثيماتيكال_سوفتماكس": "dwave.optimization.mathematical.softmax",
    "دواف_وبتيميزاتيون_ماثيماتيكال_سين": "dwave.optimization.mathematical.sin",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ضرب_مصفوفات": "dwave.optimization.mathematical.matmul",
    "دواف_وبتيميزاتيون_ماثيماتيكال_فستاك": "dwave.optimization.mathematical.vstack",
    "دواف_وبتيميزاتيون_ماثيماتيكال_كوس": "dwave.optimization.mathematical.cos",
    "دواف_وبتيميزاتيون_ماثيماتيكال_كونكاتينات": "dwave.optimization.mathematical.concatenate",
    "دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال": "dwave.optimization.mathematical.logical",
    "دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_اند": "dwave.optimization.mathematical.logical_and",
    "دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_كسور": "dwave.optimization.mathematical.logical_xor",
    "دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_نوت": "dwave.optimization.mathematical.logical_not",
    "دواف_وبتيميزاتيون_ماثيماتيكال_لوجيكال_ور": "dwave.optimization.mathematical.logical_or",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ليس_يكوال": "dwave.optimization.mathematical.less_equal",
    "دواف_وبتيميزاتيون_ماثيماتيكال_لينبروج": "dwave.optimization.mathematical.linprog",
    "دواف_وبتيميزاتيون_ماثيماتيكال_ماكسيموم": "dwave.optimization.mathematical.maximum",
    "دواف_وبتيميزاتيون_ماثيماتيكال_متوسط": "dwave.optimization.mathematical.mean",
    "دواف_وبتيميزاتيون_ماثيماتيكال_مود": "dwave.optimization.mathematical.mod",
    "دواف_وبتيميزاتيون_ماثيماتيكال_مولتيبلي": "dwave.optimization.mathematical.multiply",
    "دواف_وبتيميزاتيون_ماثيماتيكال_مينيموم": "dwave.optimization.mathematical.minimum",
    "دواف_وبتيميزاتيون_ماثيماتيكال_هستاك": "dwave.optimization.mathematical.hstack",
    "دواف_وبتيميزاتيون_ماثيماتيكال_هل_ديسجوينت_كوفير": "dwave.optimization.mathematical.is_disjoint_cover",
    "دواف_وبتيميزاتيون_ماثيماتيكال_وهير": "dwave.optimization.mathematical.where",
    "دواف_وبتيميزاتيون_ماثيماتيكال_يسين": "dwave.optimization.mathematical.isin",
    "دواف_وبتيميزاتيون_ماثيماتيكال_يكسب": "dwave.optimization.mathematical.exp",
    "دواف_وبتيميزاتيون_ماثيماتيكال_يكسبيت": "dwave.optimization.mathematical.expit",
    "دواف_وبتيميزاتيون_ماثيماتيكال_يكستراكت": "dwave.optimization.mathematical.extract",
    "دواف_وبتيميزاتيون_ماثيماتيكال_يكوال": "dwave.optimization.mathematical.equal",
    "دواف_وبتيميزاتيون_موديل_لوكيد": "dwave.optimization.model.locked",
    "دواف_وبتيميزاتيون_موديل_موديل": "dwave.optimization.model.Model",
    "دواف_وبتيميزاتيون_موديل_موديل_إلى_ملف": "dwave.optimization.model.Model.to_file",
    "دواف_وبتيميزاتيون_موديل_موديل_إلى_نيتوركس": "dwave.optimization.model.Model.to_networkx",
    "دواف_وبتيميزاتيون_موديل_موديل_بيناري": "dwave.optimization.model.Model.binary",
    "دواف_وبتيميزاتيون_موديل_موديل_ديسجوينت_بيت_سيتس": "dwave.optimization.model.Model.disjoint_bit_sets",
    "دواف_وبتيميزاتيون_موديل_موديل_ديسجوينت_ليستس": "dwave.optimization.model.Model.disjoint_lists",
    "دواف_وبتيميزاتيون_موديل_موديل_ديسجوينت_ليستس_سيمبول": "dwave.optimization.model.Model.disjoint_lists_symbol",
    "دواف_وبتيميزاتيون_موديل_موديل_ضبط": "dwave.optimization.model.Model.set",
    "دواف_وبتيميزاتيون_موديل_موديل_فيسيبل": "dwave.optimization.model.Model.feasible",
    "دواف_وبتيميزاتيون_موديل_موديل_قائمة": "dwave.optimization.model.Model.list",
    "دواف_وبتيميزاتيون_موديل_موديل_قفل": "dwave.optimization.model.Model.lock",
    "دواف_وبتيميزاتيون_موديل_موديل_كوادراتيك_موديل": "dwave.optimization.model.Model.quadratic_model",
    "دواف_وبتيميزاتيون_موديل_موديل_كونستانت": "dwave.optimization.model.Model.constant",
    "دواف_وبتيميزاتيون_موديل_موديل_مينيميز": "dwave.optimization.model.Model.minimize",
    "دواف_وبتيميزاتيون_موديل_موديل_ونلوك": "dwave.optimization.model.Model.unlock",
    "دواف_وبتيميزاتيون_موديل_موديل_ينبوت": "dwave.optimization.model.Model.input",
    "دواف_وبتيميزاتيون_موديل_موديل_ينتيجير": "dwave.optimization.model.Model.integer",
}

DWAVE_CONSTS = {
}

IMPORT_MODULES = ['dwave', 'dwave.optimization', 'dwave.optimization.expression', 'dwave.optimization.generators', 'dwave.optimization.mathematical', 'dwave.optimization.model', 'dwave.optimization.states', 'dwave.optimization.symbols.accumulate_zip', 'dwave.optimization.symbols.binaryop', 'dwave.optimization.symbols.collections', 'dwave.optimization.symbols.constants', 'dwave.optimization.symbols.creation', 'dwave.optimization.symbols.flow', 'dwave.optimization.symbols.indexing', 'dwave.optimization.symbols.inputs', 'dwave.optimization.symbols.interpolation', 'dwave.optimization.symbols.linear_algebra', 'dwave.optimization.symbols.lp', 'dwave.optimization.symbols.manipulation', 'dwave.optimization.symbols.naryop', 'dwave.optimization.symbols.numbers', 'dwave.optimization.symbols.quadratic_model', 'dwave.optimization.symbols.reduce', 'dwave.optimization.symbols.set_routines', 'dwave.optimization.symbols.softmax', 'dwave.optimization.symbols.sorting', 'dwave.optimization.symbols.statistics', 'dwave.optimization.symbols.unaryop']
IMPORT_CHECK = r"(?<![\w.])(?:dwave)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DWAVE_HELP = [
    "# dwave - مكتبة dwave للغة APL",
]

_DWAVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dwave_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DWAVE_CONSTS:
        return DWAVE_CONSTS[word]
    if word in DWAVE_FUNCS:
        return DWAVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DWAVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DWAVE_TOKEN.sub(_dwave_replace, text)
