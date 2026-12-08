"""مولّد تلقائياً — مكتبة datamol لـ APL.

مكتبة datamol للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datamol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAMOL_FUNCS = {
    "داتامول_اليجن_اوتو_اليجن_كثير": "datamol.align.auto_align_many",
    "داتامول_اليجن_تيمبلات_اليجن": "datamol.align.template_align",
    "داتامول_اليجن_كومبوت_2_د_كوردس": "datamol.align.compute_2d_coords",
    "داتامول_بيانات_افتح_داتامول_بيانات_ملف": "datamol.data.open_datamol_data_file",
    "داتامول_بيانات_تشيمبل_دروجس": "datamol.data.chembl_drugs",
    "داتامول_بيانات_تشيمبل_سامبليس": "datamol.data.chembl_samples",
    "داتامول_بيانات_سولوبيليتي": "datamol.data.solubility",
    "داتامول_بيانات_فريسولف": "datamol.data.freesolv",
    "داتامول_بيانات_كدك_2": "datamol.data.cdk2",
    "داتامول_جراف_إلى_جراف": "datamol.graph.to_graph",
    "داتامول_جراف_جلب_كل_مسار_بيتوين": "datamol.graph.get_all_path_between",
    "داتامول_جراف_ريوردير_مول_فروم_تيمبلات": "datamol.graph.reorder_mol_from_template",
    "داتامول_جراف_طابق_موليكولار_جرافس": "datamol.graph.match_molecular_graphs",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_اروماتيك_اتومس": "datamol.descriptors.descriptors.n_aromatic_atoms",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_اروماتيك_اتومس_بروبورتيون": "datamol.descriptors.descriptors.n_aromatic_atoms_proportion",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_اروماتيك_هيتيروسيليس": "datamol.descriptors.descriptors.n_aromatic_heterocyles",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_اليفاتيك_هيتيروسيليس": "datamol.descriptors.descriptors.n_aliphatic_heterocyles",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_تشارجيد_اتومس": "datamol.descriptors.descriptors.n_charged_atoms",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_ريجيد_بوندس": "datamol.descriptors.descriptors.n_rigid_bonds",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_ساتوراتيد_هيتيروسيليس": "datamol.descriptors.descriptors.n_saturated_heterocyles",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_ستيريو_سينتيرس": "datamol.descriptors.descriptors.n_stereo_centers",
    "داتامول_ديسكريبتورس_ديسكريبتورس_ن_ستيريو_سينتيرس_ونسبيسيفيد": "datamol.descriptors.descriptors.n_stereo_centers_unspecified",
    "داتامول_ديسكريبتورس_كومبوت_أي_ردكيت_ديسكريبتور": "datamol.descriptors.compute.any_rdkit_descriptor",
    "داتامول_ديسكريبتورس_كومبوت_باتش_كومبوت_كثير_ديسكريبتورس": "datamol.descriptors.compute.batch_compute_many_descriptors",
    "داتامول_ديسكريبتورس_كومبوت_كومبوت_كثير_ديسكريبتورس": "datamol.descriptors.compute.compute_many_descriptors",
    "داتامول_سجل_ديسابل_ردكيت_سجل": "datamol.log.disable_rdkit_log",
    "داتامول_سجل_نو_ردكيت_سجل": "datamol.log.no_rdkit_log",
    "داتامول_سجل_ويثاوت_ردكيت_سجل": "datamol.log.without_rdkit_log",
    "داتامول_سجل_ينابل_ردكيت_سجل": "datamol.log.enable_rdkit_log",
    "داتامول_سيميلاريتي_بديست": "datamol.similarity.pdist",
    "داتامول_سيميلاريتي_كديست": "datamol.similarity.cdist",
    "داتامول_فب_إلى_فب": "datamol.fp.to_fp",
    "داتامول_فب_فب_إلى_اري": "datamol.fp.fp_to_array",
    "داتامول_فب_فولد_عدد_فب": "datamol.fp.fold_count_fp",
    "داتامول_فب_قائمة_سوبورتيد_فينجيربرينتس": "datamol.fp.list_supported_fingerprints",
    "داتامول_فيز_وتيلس_إلى_ردكيت_كولور": "datamol.viz.utils.to_rdkit_color",
    "داتامول_فيز_وتيلس_بريبار_مول_فور_دراوينج": "datamol.viz.utils.prepare_mol_for_drawing",
    "داتامول_فيز_وتيلس_دراوير_إلى_يماج": "datamol.viz.utils.drawer_to_image",
    "داتامول_فيز_وتيلس_هل_يبيثون_سيسيون": "datamol.viz.utils.is_ipython_session",
    "داتامول_فيز_وتيلس_يماج_إلى_ملف": "datamol.viz.utils.image_to_file",
    "داتامول_كلوستير_اسيجن_إلى_سينترويدس": "datamol.cluster.assign_to_centroids",
    "داتامول_كلوستير_بيك_ديفيرس": "datamol.cluster.pick_diverse",
    "داتامول_كلوستير_بيك_سينترويدس": "datamol.cluster.pick_centroids",
    "داتامول_كلوستير_كلوستير_مولس": "datamol.cluster.cluster_mols",
    "داتامول_كونفيرت_إلى_بيناري": "datamol.convert.to_binary",
    "داتامول_كونفيرت_إلى_دف": "datamol.convert.to_df",
    "داتامول_كونفيرت_إلى_سمارتس": "datamol.convert.to_smarts",
    "داتامول_كونفيرت_إلى_سميليس": "datamol.convert.to_smiles",
    "داتامول_كونفيرت_إلى_سيلفيس": "datamol.convert.to_selfies",
    "داتامول_كونفيرت_إلى_قاموس": "datamol.convert.to_dict",
    "داتامول_كونفيرت_إلى_ينتشي": "datamol.convert.to_inchi",
    "داتامول_كونفيرت_إلى_ينتشي_نون_ستاندارد": "datamol.convert.to_inchi_non_standard",
    "داتامول_كونفيرت_إلى_ينتشيكي": "datamol.convert.to_inchikey",
    "داتامول_كونفيرت_إلى_ينتشيكي_نون_ستاندارد": "datamol.convert.to_inchikey_non_standard",
    "داتامول_كونفيرت_ريندير_مول_دف": "datamol.convert.render_mol_df",
    "داتامول_كونفيرت_سميليس_اس_سمارتس": "datamol.convert.smiles_as_smarts",
    "داتامول_كونفيرت_فروم_دف": "datamol.convert.from_df",
    "داتامول_كونفيرت_فروم_سمارتس": "datamol.convert.from_smarts",
    "داتامول_كونفيرت_فروم_سيلفيس": "datamol.convert.from_selfies",
    "داتامول_كونفيرت_فروم_قاموس": "datamol.convert.from_dict",
    "داتامول_كونفيرت_فروم_ينتشي": "datamol.convert.from_inchi",
    "داتامول_مكس_جد_مكس": "datamol.mcs.find_mcs",
    "داتامول_مول_أضف_هس": "datamol.mol.add_hs",
    "داتامول_مول_إلى_سكافولد_موركو": "datamol.mol.to_scaffold_murcko",
    "داتامول_مول_إلى_مول": "datamol.mol.to_mol",
    "داتامول_مول_إلى_نيوترال": "datamol.mol.to_neutral",
    "داتامول_مول_اتوم_قائمة_إلى_بوند": "datamol.mol.atom_list_to_bond",
    "داتامول_مول_اتوم_ينديسيس_إلى_مول": "datamol.mol.atom_indices_to_mol",
    "داتامول_مول_احذف_دوميس": "datamol.mol.remove_dummies",
    "داتامول_مول_احذف_سالتس_سولفينتس": "datamol.mol.remove_salts_solvents",
    "داتامول_مول_احذف_هس": "datamol.mol.remove_hs",
    "داتامول_مول_ادجوست_سينجليتون": "datamol.mol.adjust_singleton",
    "داتامول_مول_امسح_اتوم_بروبس": "datamol.mol.clear_atom_props",
    "داتامول_مول_امسح_اتوم_طبّق_رقم": "datamol.mol.clear_atom_map_number",
    "داتامول_مول_امسح_مول_بروبس": "datamol.mol.clear_mol_props",
    "داتامول_مول_انسخ_مول": "datamol.mol.copy_mol",
    "داتامول_مول_انسخ_مول_بروبس": "datamol.mol.copy_mol_props",
    "داتامول_مول_بروتيكت_اتومس": "datamol.mol.protect_atoms",
    "داتامول_مول_جلب_اتوم_بوسيتيونس": "datamol.mol.get_atom_positions",
    "داتامول_مول_ديكريس_بوند": "datamol.mol.decrease_bond",
    "داتامول_مول_راندوميز_اتومس": "datamol.mol.randomize_atoms",
    "داتامول_مول_ريبلاك_دوميس_اتومس": "datamol.mol.replace_dummies_atoms",
    "داتامول_مول_ريوردير_اتومس": "datamol.mol.reorder_atoms",
    "داتامول_مول_سام_مول": "datamol.mol.same_mol",
    "داتامول_مول_سانيتيز_أول": "datamol.mol.sanitize_first",
    "داتامول_مول_سانيتيز_سميليس": "datamol.mol.sanitize_smiles",
    "داتامول_مول_سانيتيز_مول": "datamol.mol.sanitize_mol",
    "داتامول_مول_ستاندارديز_سميليس": "datamol.mol.standardize_smiles",
    "داتامول_مول_ستاندارديز_مول": "datamol.mol.standardize_mol",
    "داتامول_مول_ستريب_مول_إلى_كور": "datamol.mol.strip_mol_to_core",
    "داتامول_مول_سوبستروكتور_ماتشينج_بوندس": "datamol.mol.substructure_matching_bonds",
    "داتامول_مول_ضبط_اتوم_بوسيتيونس": "datamol.mol.set_atom_positions",
    "داتامول_مول_ضبط_داتيف_بوندس": "datamol.mol.set_dative_bonds",
    "داتامول_مول_ضبط_مول_بروبس": "datamol.mol.set_mol_props",
    "داتامول_مول_فريد_يد": "datamol.mol.unique_id",
    "داتامول_مول_فيكس_فالينك": "datamol.mol.fix_valence",
    "داتامول_مول_فيكس_فالينك_تشارج": "datamol.mol.fix_valence_charge",
    "داتامول_مول_فيكس_مول": "datamol.mol.fix_mol",
    "داتامول_مول_كومبوت_رينج_سيستيم": "datamol.mol.compute_ring_system",
    "داتامول_مول_كيب_لارجيست_فراجمينت": "datamol.mol.keep_largest_fragment",
    "داتامول_مول_ماك_سكافولد_جينيريك": "datamol.mol.make_scaffold_generic",
    "داتامول_مول_هاش_مول": "datamol.mol.hash_mol",
    "داتامول_مول_هل_ترانسيتيون_ميتال": "datamol.mol.is_transition_metal",
    "داتامول_مول_ينكوريكت_فالينك": "datamol.mol.incorrect_valence",
    "داتامول_مولار_سجل_إلى_مولار": "datamol.molar.log_to_molar",
    "داتامول_مولار_مولار_إلى_سجل": "datamol.molar.molar_to_log",
    "داتامول_وتيلس_بيرف_هومان_دوراتيون": "datamol.utils.perf.human_duration",
    "داتامول_وتيلس_بيرف_واتش_دوراتيون": "datamol.utils.perf.watch_duration",
    "داتامول_وتيلس_جوبس_باراليليزيد": "datamol.utils.jobs.parallelized",
    "داتامول_وتيلس_جوبس_باراليليزيد_ويث_باتشيس": "datamol.utils.jobs.parallelized_with_batches",
    "داتامول_وتيلس_جوبس_جوب_رونير": "datamol.utils.jobs.JobRunner",
    "داتامول_وتيلس_جوبس_جوب_رونير_باراليل": "datamol.utils.jobs.JobRunner.parallel",
    "داتامول_وتيلس_جوبس_جوب_رونير_جلب_مكرر_طول": "datamol.utils.jobs.JobRunner.get_iterator_length",
    "داتامول_وتيلس_جوبس_جوب_رونير_سيكوينتيال": "datamol.utils.jobs.JobRunner.sequential",
    "داتامول_وتيلس_جوبس_جوب_رونير_وراب_فن": "datamol.utils.jobs.JobRunner.wrap_fn",
    "داتامول_وتيلس_ديكوراتورس_ديسابل_عند_وس": "datamol.utils.decorators.disable_on_os",
    "داتامول_وتيلس_فس_اربط": "datamol.utils.fs.join",
    "داتامول_وتيلس_فس_انسخ_دير": "datamol.utils.fs.copy_dir",
    "داتامول_وتيلس_فس_انسخ_ملف": "datamol.utils.fs.copy_file",
    "داتامول_وتيلس_فس_جلب_باسينام": "datamol.utils.fs.get_basename",
    "داتامول_وتيلس_فس_جلب_بروتوكول": "datamol.utils.fs.get_protocol",
    "داتامول_وتيلس_فس_جلب_حجم": "datamol.utils.fs.get_size",
    "داتامول_وتيلس_فس_جلب_ذاكرة_مؤقتة_دير": "datamol.utils.fs.get_cache_dir",
    "داتامول_وتيلس_فس_جلب_مابير": "datamol.utils.fs.get_mapper",
    "داتامول_وتيلس_فس_جلب_يكستينسيون": "datamol.utils.fs.get_extension",
    "داتامول_وتيلس_فس_جلوب": "datamol.utils.fs.glob",
    "داتامول_وتيلس_فس_مد_5": "datamol.utils.fs.md5",
    "داتامول_وتيلس_فس_مكدير": "datamol.utils.fs.mkdir",
    "داتامول_وتيلس_فس_هل_دير": "datamol.utils.fs.is_dir",
    "داتامول_وتيلس_فس_هل_لوكال_مسار": "datamol.utils.fs.is_local_path",
    "داتامول_وتيلس_فس_هل_ملف": "datamol.utils.fs.is_file",
    "داتامول_وتيلس_فس_يكسيستس": "datamol.utils.fs.exists",
    "داتامول_يو_إلى_بدبفيل": "datamol.io.to_pdbfile",
    "داتامول_يو_إلى_بدبلوك": "datamol.io.to_pdbblock",
    "داتامول_يو_إلى_سدف": "datamol.io.to_sdf",
    "داتامول_يو_إلى_سمي": "datamol.io.to_smi",
    "داتامول_يو_إلى_كسلسكس": "datamol.io.to_xlsx",
    "داتامول_يو_إلى_مولبلوك": "datamol.io.to_molblock",
    "داتامول_يو_افتح_دف": "datamol.io.open_df",
    "داتامول_يو_اقرأ_بدبفيل": "datamol.io.read_pdbfile",
    "داتامول_يو_اقرأ_بدبلوك": "datamol.io.read_pdbblock",
    "داتامول_يو_اقرأ_سدف": "datamol.io.read_sdf",
    "داتامول_يو_اقرأ_سمي": "datamol.io.read_smi",
    "داتامول_يو_اقرأ_كسف": "datamol.io.read_csv",
    "داتامول_يو_اقرأ_مول_2_ملف": "datamol.io.read_mol2file",
    "داتامول_يو_اقرأ_مولبلوك": "datamol.io.read_molblock",
    "داتامول_يو_اقرأ_يكسيل": "datamol.io.read_excel",
    "داتامول_يو_ساف_دف": "datamol.io.save_df",
}

DATAMOL_CONSTS = {
    "داتامول_TYPE_تشيكينج": "datamol.TYPE_CHECKING",
    "داتامول_مول_SALT_سولفينت_PATH": "datamol.mol.SALT_SOLVENT_PATH",
    "داتامول_مول_اروماتيك_BOND": "datamol.mol.AROMATIC_BOND",
    "داتامول_مول_تريبل_BOND": "datamol.mol.TRIPLE_BOND",
    "داتامول_مول_داتيف_BOND": "datamol.mol.DATIVE_BOND",
    "داتامول_مول_داوبل_BOND": "datamol.mol.DOUBLE_BOND",
    "داتامول_مول_سينجل_BOND": "datamol.mol.SINGLE_BOND",
    "داتامول_مول_ونسبيسيفيد_BOND": "datamol.mol.UNSPECIFIED_BOND",
}

IMPORT_MODULES = ['datamol', 'datamol.align', 'datamol.cluster', 'datamol.convert', 'datamol.data', 'datamol.descriptors.compute', 'datamol.descriptors.descriptors', 'datamol.fp', 'datamol.graph', 'datamol.io', 'datamol.log', 'datamol.mcs', 'datamol.mol', 'datamol.molar', 'datamol.predictors.esol', 'datamol.similarity', 'datamol.utils.decorators', 'datamol.utils.fs', 'datamol.utils.jobs', 'datamol.utils.perf', 'datamol.viz.utils']
IMPORT_CHECK = r"(?<![\w.])(?:datamol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAMOL_HELP = [
    "# datamol - مكتبة datamol للغة APL",
]

_DATAMOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datamol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAMOL_CONSTS:
        return DATAMOL_CONSTS[word]
    if word in DATAMOL_FUNCS:
        return DATAMOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAMOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAMOL_TOKEN.sub(_datamol_replace, text)
