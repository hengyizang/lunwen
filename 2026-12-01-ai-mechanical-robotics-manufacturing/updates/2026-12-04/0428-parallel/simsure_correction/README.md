# SimSure-100K 04:23 revision correction

上海时间2026-12-04 04:23，公开仓与terms仓在01:33/02:45固定版本之后更新。逐revision树差分表明公开仓当前head树净增910,980 bytes；02:45后四次提交新增611条visual placements（grutopia 226、objaverse_art 256、simready 129），并把39个`has_grasps`从false修正为true。terms仓索引重写后head树净减192,560 bytes。平台`usedStorage`包含LFS历史对象，不能与当前head树字节混写。

当前公开仓仍为85,879对象（19,585 articulated），terms仓20,808对象（5,067 articulated），合计106,687/24,652；许可计数也未变。因此这是D139版本与规模口径修正，不是新增数据集或新增对象。`sample15_clean.csv`覆盖八来源和多种许可；其中9条CC BY 4.0对象的归属见`ccby_sample9_manifest.csv`。本批不复制3D主体。
