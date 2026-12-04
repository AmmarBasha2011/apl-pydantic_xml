"""مولّد تلقائياً — مكتبة pydantic_xml لـ APL.

مكتبة pydantic_xml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_xml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_XML_FUNCS = {
    "بيدانتيك_كسمل_إعداد_سترتوبول": "pydantic_xml.config.strtobool",
    "بيدانتيك_كسمل_تيبيديفس_ينتيتي_لوكاتيون": "pydantic_xml.typedefs.EntityLocation",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي": "pydantic_xml.serializers.serializer.SchemaTypeFamily",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_سيرياليزير": "pydantic_xml.serializers.serializer.Serializer",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_سيرياليزير_بارس_كور_ستشيما": "pydantic_xml.serializers.serializer.Serializer.parse_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_سيرياليزير_بريبروسيس_ستشيما": "pydantic_xml.serializers.serializer.Serializer.preprocess_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.serializer.Serializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_سيرياليزير_سيرياليز": "pydantic_xml.serializers.serializer.Serializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_سيرياليزير_سيليكت_سيرياليزير": "pydantic_xml.serializers.serializer.Serializer.select_serializer",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ينكود_بريميتيف": "pydantic_xml.serializers.serializer.encode_primitive",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_بريميتيف_نوع_سيرياليزير": "pydantic_xml.serializers.factories.union.PrimitiveTypeSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_بريميتيف_نوع_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.union.PrimitiveTypeSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_بريميتيف_نوع_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.union.PrimitiveTypeSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_بريميتيف_نوع_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.union.PrimitiveTypeSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.union.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_موديل_سيرياليزير": "pydantic_xml.serializers.factories.union.ModelSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_موديل_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.union.ModelSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_موديل_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.union.ModelSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_اتحاد_موديل_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.union.ModelSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_استدعاء_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.call.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_اتريبوت_سيرياليزير": "pydantic_xml.serializers.factories.primitive.AttributeSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_اتريبوت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.primitive.AttributeSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_اتريبوت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.primitive.AttributeSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_اتريبوت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.primitive.AttributeSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.primitive.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_نص_سيرياليزير": "pydantic_xml.serializers.factories.primitive.TextSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_نص_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.primitive.TextSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_نص_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.primitive.TextSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_نص_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.primitive.TextSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_يليمينت_سيرياليزير": "pydantic_xml.serializers.factories.primitive.ElementSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_يليمينت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.primitive.ElementSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_يليمينت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.primitive.ElementSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_بريميتيف_يليمينت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.primitive.ElementSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_تاجيد_اتحاد_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.tagged_union.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_تاجيد_اتحاد_موديل_سيرياليزير": "pydantic_xml.serializers.factories.tagged_union.ModelSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_تاجيد_اتحاد_موديل_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.tagged_union.ModelSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_تاجيد_اتحاد_موديل_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.tagged_union.ModelSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_تاجيد_اتحاد_موديل_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.tagged_union.ModelSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_تيبيد_مابينج_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.typed_mapping.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_راو_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.raw.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_راو_يليمينت_سيرياليزير": "pydantic_xml.serializers.factories.raw.ElementSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_راو_يليمينت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.raw.ElementSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_راو_يليمينت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.raw.ElementSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_راو_يليمينت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.raw.ElementSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_صف_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.tuple.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_غلاف_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.wrapper.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_غلاف_يليمينت_مسار_سيرياليزير": "pydantic_xml.serializers.factories.wrapper.ElementPathSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_غلاف_يليمينت_مسار_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.wrapper.ElementPathSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_غلاف_يليمينت_مسار_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.wrapper.ElementPathSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_غلاف_يليمينت_مسار_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.wrapper.ElementPathSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_اتريبوتيس_سيرياليزير": "pydantic_xml.serializers.factories.mapping.AttributesSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_اتريبوتيس_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.mapping.AttributesSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_اتريبوتيس_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.mapping.AttributesSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_اتريبوتيس_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.mapping.AttributesSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.mapping.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_يليمينت_سيرياليزير": "pydantic_xml.serializers.factories.mapping.ElementSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_يليمينت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.mapping.ElementSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_يليمينت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.mapping.ElementSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_مابينج_يليمينت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.mapping.ElementSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_أساس_موديل_سيرياليزير": "pydantic_xml.serializers.factories.model.BaseModelSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_روت_موديل_سيرياليزير": "pydantic_xml.serializers.factories.model.RootModelSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_روت_موديل_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.model.RootModelSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_روت_موديل_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.model.RootModelSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_روت_موديل_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.model.RootModelSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.model.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_بروكسي_سيرياليزير": "pydantic_xml.serializers.factories.model.ModelProxySerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_بروكسي_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.model.ModelProxySerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_بروكسي_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.model.ModelProxySerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_بروكسي_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.model.ModelProxySerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_سيرياليزير": "pydantic_xml.serializers.factories.model.ModelSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.model.ModelSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.model.ModelSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_موديل_موديل_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.model.ModelSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_ناميد_صف_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.named_tuple.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_ناميد_صف_يليمينت_سيرياليزير": "pydantic_xml.serializers.factories.named_tuple.ElementSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_ناميد_صف_يليمينت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.named_tuple.ElementSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_ناميد_صف_يليمينت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.named_tuple.ElementSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_ناميد_صف_يليمينت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.named_tuple.ElementSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هل_ينستانك_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.is_instance.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هوموجينياوس_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.homogeneous.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هوموجينياوس_يليمينت_سيرياليزير": "pydantic_xml.serializers.factories.homogeneous.ElementSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هوموجينياوس_يليمينت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.homogeneous.ElementSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هوموجينياوس_يليمينت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.homogeneous.ElementSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هوموجينياوس_يليمينت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.homogeneous.ElementSerializer.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هيتيروجينياوس_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.heterogeneous.from_core_schema",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هيتيروجينياوس_يليمينت_سيرياليزير": "pydantic_xml.serializers.factories.heterogeneous.ElementSerializer",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هيتيروجينياوس_يليمينت_سيرياليزير_ديسيرياليز": "pydantic_xml.serializers.factories.heterogeneous.ElementSerializer.deserialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هيتيروجينياوس_يليمينت_سيرياليزير_سيرياليز": "pydantic_xml.serializers.factories.heterogeneous.ElementSerializer.serialize",
    "بيدانتيك_كسمل_سيرياليزيرس_فاكتوريس_هيتيروجينياوس_يليمينت_سيرياليزير_فروم_كور_ستشيما": "pydantic_xml.serializers.factories.heterogeneous.ElementSerializer.from_core_schema",
    "بيدانتيك_كسمل_فيلدس_اتر": "pydantic_xml.fields.attr",
    "بيدانتيك_كسمل_فيلدس_بريبار_فيلد_كوارجس": "pydantic_xml.fields.prepare_field_kwargs",
    "بيدانتيك_كسمل_فيلدس_كسمل_فيلد_سيرياليزير": "pydantic_xml.fields.XmlFieldSerializer",
    "بيدانتيك_كسمل_فيلدس_كسمل_فيلد_سيرياليزير_2": "pydantic_xml.fields.xml_field_serializer",
    "بيدانتيك_كسمل_فيلدس_كسمل_فيلد_فاليداتور": "pydantic_xml.fields.XmlFieldValidator",
    "بيدانتيك_كسمل_فيلدس_كسمل_فيلد_فاليداتور_2": "pydantic_xml.fields.xml_field_validator",
    "بيدانتيك_كسمل_فيلدس_كسمل_ينتيتي_معلومات": "pydantic_xml.fields.XmlEntityInfo",
    "بيدانتيك_كسمل_فيلدس_كسمل_ينتيتي_معلومات_P": "pydantic_xml.fields.XmlEntityInfoP",
    "بيدانتيك_كسمل_فيلدس_كسمل_ينتيتي_معلومات_ميرج": "pydantic_xml.fields.XmlEntityInfo.merge",
    "بيدانتيك_كسمل_فيلدس_كومبوتيد_اتر": "pydantic_xml.fields.computed_attr",
    "بيدانتيك_كسمل_فيلدس_كومبوتيد_كسمل_ينتيتي_معلومات": "pydantic_xml.fields.ComputedXmlEntityInfo",
    "بيدانتيك_كسمل_فيلدس_كومبوتيد_يليمينت": "pydantic_xml.fields.computed_element",
    "بيدانتيك_كسمل_فيلدس_كومبوتيد_ينتيتي": "pydantic_xml.fields.computed_entity",
    "بيدانتيك_كسمل_فيلدس_نو_كسمل": "pydantic_xml.fields.NoXml",
    "بيدانتيك_كسمل_فيلدس_ورابيد": "pydantic_xml.fields.wrapped",
    "بيدانتيك_كسمل_فيلدس_يكستراكت_فيلد_كسمل_ينتيتي_معلومات": "pydantic_xml.fields.extract_field_xml_entity_info",
    "بيدانتيك_كسمل_فيلدس_يليمينت": "pydantic_xml.fields.element",
    "بيدانتيك_كسمل_كومبات_بارس_فيرسيون": "pydantic_xml.compat.parse_version",
    "بيدانتيك_كسمل_كومبات_ميرج_فيلد_ينفوس": "pydantic_xml.compat.merge_field_infos",
    "بيدانتيك_كسمل_موديل_أساس_كسمل_موديل": "pydantic_xml.model.BaseXmlModel",
    "بيدانتيك_كسمل_موديل_أساس_كسمل_موديل_إلى_كسمل": "pydantic_xml.model.BaseXmlModel.to_xml",
    "بيدانتيك_كسمل_موديل_أساس_كسمل_موديل_إلى_كسمل_تري": "pydantic_xml.model.BaseXmlModel.to_xml_tree",
    "بيدانتيك_كسمل_موديل_أساس_كسمل_موديل_فروم_كسمل": "pydantic_xml.model.BaseXmlModel.from_xml",
    "بيدانتيك_كسمل_موديل_أساس_كسمل_موديل_فروم_كسمل_تري": "pydantic_xml.model.BaseXmlModel.from_xml_tree",
    "بيدانتيك_كسمل_موديل_أساس_كسمل_موديل_موديل_ريبويلد": "pydantic_xml.model.BaseXmlModel.model_rebuild",
    "بيدانتيك_كسمل_موديل_إنشاء_موديل": "pydantic_xml.model.create_model",
    "بيدانتيك_كسمل_موديل_روت_كسمل_موديل": "pydantic_xml.model.RootXmlModel",
    "بيدانتيك_كسمل_موديل_روت_كسمل_موديل_ميتا": "pydantic_xml.model.RootXmlModelMeta",
    "بيدانتيك_كسمل_موديل_روت_موديل_روت_موديل_روت_نوع": "pydantic_xml.model.RootModel[~RootModelRootType]",
    "بيدانتيك_كسمل_موديل_كسمل_موديل_ميتا": "pydantic_xml.model.XmlModelMeta",
    "بيدانتيك_كسمل_ميبي_بلوجين": "pydantic_xml.mypy.plugin",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_بلوجين": "pydantic_xml.mypy.PydanticXmlPlugin",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_بلوجين_جلب_ميتاكلاس_هوك": "pydantic_xml.mypy.PydanticXmlPlugin.get_metaclass_hook",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_موديل_ترانسفورمير": "pydantic_xml.mypy.PydanticXmlModelTransformer",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_موديل_ترانسفورمير_جلب_الياس_معلومات": "pydantic_xml.mypy.PydanticXmlModelTransformer.get_alias_info",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_موديل_ترانسفورمير_جلب_صارم": "pydantic_xml.mypy.PydanticXmlModelTransformer.get_strict",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_موديل_ترانسفورمير_جلب_يملك_افتراضي": "pydantic_xml.mypy.PydanticXmlModelTransformer.get_has_default",
    "بيدانتيك_كسمل_ميبي_بيدانتيك_كسمل_موديل_ترانسفورمير_هل_فيلد_فروزين": "pydantic_xml.mypy.PydanticXmlModelTransformer.is_field_frozen",
    "بيدانتيك_كسمل_وتيلس_Q_اسم": "pydantic_xml.utils.QName",
    "بيدانتيك_كسمل_وتيلس_Q_اسم_فروم_الياس": "pydantic_xml.utils.QName.from_alias",
    "بيدانتيك_كسمل_وتيلس_Q_اسم_فروم_وري": "pydantic_xml.utils.QName.from_uri",
    "بيدانتيك_كسمل_وتيلس_جلب_سلوتس": "pydantic_xml.utils.get_slots",
    "بيدانتيك_كسمل_وتيلس_ريجيستير_نسماب": "pydantic_xml.utils.register_nsmap",
    "بيدانتيك_كسمل_وتيلس_سيليكت_نس": "pydantic_xml.utils.select_ns",
    "بيدانتيك_كسمل_وتيلس_ضبط_فاليداتيون_خطأ_ساورسيلين": "pydantic_xml.utils.set_validation_error_sourceline",
    "بيدانتيك_كسمل_وتيلس_ميرج_نسمابس": "pydantic_xml.utils.merge_nsmaps",
    "بيدانتيك_كسمل_وتيلس_ينتو_فاليداتيون_خطأ": "pydantic_xml.utils.into_validation_error",
    "بيدانتيك_كسمل_يرورس_أساس_خطأ": "pydantic_xml.errors.BaseError",
    "بيدانتيك_كسمل_يرورس_بارسينج_خطأ": "pydantic_xml.errors.ParsingError",
    "بيدانتيك_كسمل_يرورس_سيرياليزاتيون_خطأ": "pydantic_xml.errors.SerializationError",
    "بيدانتيك_كسمل_يرورس_موديل_خطأ": "pydantic_xml.errors.ModelError",
    "بيدانتيك_كسمل_يرورس_موديل_فيلد_خطأ": "pydantic_xml.errors.ModelFieldError",
}

PYDANTIC_XML_CONSTS = {
    "بيدانتيك_كسمل_إعداد_FORCE_STD_XML": "pydantic_xml.config.FORCE_STD_XML",
    "بيدانتيك_كسمل_إعداد_ريجيستير_NS_بريفيكسيس": "pydantic_xml.config.REGISTER_NS_PREFIXES",
    "بيدانتيك_كسمل_تيبيديفس_ينتيتي_لوكاتيون_اتريبوت": "pydantic_xml.typedefs.EntityLocation.ATTRIBUTE",
    "بيدانتيك_كسمل_تيبيديفس_ينتيتي_لوكاتيون_ورابيد": "pydantic_xml.typedefs.EntityLocation.WRAPPED",
    "بيدانتيك_كسمل_تيبيديفس_ينتيتي_لوكاتيون_يليمينت": "pydantic_xml.typedefs.EntityLocation.ELEMENT",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_CALL": "pydantic_xml.serializers.serializer.SchemaTypeFamily.CALL",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_IS_ينستانك": "pydantic_xml.serializers.serializer.SchemaTypeFamily.IS_INSTANCE",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_JSON_OR_بيثون": "pydantic_xml.serializers.serializer.SchemaTypeFamily.JSON_OR_PYTHON",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_META": "pydantic_xml.serializers.serializer.SchemaTypeFamily.META",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_MODEL": "pydantic_xml.serializers.serializer.SchemaTypeFamily.MODEL",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_NAMED_TUPLE": "pydantic_xml.serializers.serializer.SchemaTypeFamily.NAMED_TUPLE",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_TUPLE": "pydantic_xml.serializers.serializer.SchemaTypeFamily.TUPLE",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_TYPED_مابينج": "pydantic_xml.serializers.serializer.SchemaTypeFamily.TYPED_MAPPING",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_UNION": "pydantic_xml.serializers.serializer.SchemaTypeFamily.UNION",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_بريميتيف": "pydantic_xml.serializers.serializer.SchemaTypeFamily.PRIMITIVE",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_تاجيد_UNION": "pydantic_xml.serializers.serializer.SchemaTypeFamily.TAGGED_UNION",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_ديفينيتيون_REF": "pydantic_xml.serializers.serializer.SchemaTypeFamily.DEFINITION_REF",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_ديفينيتيونس": "pydantic_xml.serializers.serializer.SchemaTypeFamily.DEFINITIONS",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_مابينج": "pydantic_xml.serializers.serializer.SchemaTypeFamily.MAPPING",
    "بيدانتيك_كسمل_سيرياليزيرس_سيرياليزير_ستشيما_نوع_فاميلي_هوموجينياوس_كوليكتيون": "pydantic_xml.serializers.serializer.SchemaTypeFamily.HOMOGENEOUS_COLLECTION",
    "بيدانتيك_كسمل_ميبي_ATTR_فولنام": "pydantic_xml.mypy.ATTR_FULLNAME",
    "بيدانتيك_كسمل_ميبي_MODEL_ميتاكلاس_فولنام": "pydantic_xml.mypy.MODEL_METACLASS_FULLNAME",
    "بيدانتيك_كسمل_ميبي_ورابيد_فولنام": "pydantic_xml.mypy.WRAPPED_FULLNAME",
    "بيدانتيك_كسمل_ميبي_يليمينت_فولنام": "pydantic_xml.mypy.ELEMENT_FULLNAME",
}

IMPORT_MODULES = ['pydantic_xml', 'pydantic_xml.compat', 'pydantic_xml.config', 'pydantic_xml.element.element', 'pydantic_xml.element.native.lxml', 'pydantic_xml.element.native.std', 'pydantic_xml.element.utils', 'pydantic_xml.errors', 'pydantic_xml.fields', 'pydantic_xml.model', 'pydantic_xml.mypy', 'pydantic_xml.serializers.factories.call', 'pydantic_xml.serializers.factories.heterogeneous', 'pydantic_xml.serializers.factories.homogeneous', 'pydantic_xml.serializers.factories.is_instance', 'pydantic_xml.serializers.factories.mapping', 'pydantic_xml.serializers.factories.model', 'pydantic_xml.serializers.factories.named_tuple', 'pydantic_xml.serializers.factories.primitive', 'pydantic_xml.serializers.factories.raw', 'pydantic_xml.serializers.factories.tagged_union', 'pydantic_xml.serializers.factories.tuple', 'pydantic_xml.serializers.factories.typed_mapping', 'pydantic_xml.serializers.factories.union', 'pydantic_xml.serializers.factories.wrapper', 'pydantic_xml.serializers.serializer', 'pydantic_xml.typedefs', 'pydantic_xml.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_xml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_XML_HELP = [
    "# pydantic_xml - مكتبة pydantic_xml للغة APL",
]

_PYDANTIC_XML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_xml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_XML_CONSTS:
        return PYDANTIC_XML_CONSTS[word]
    if word in PYDANTIC_XML_FUNCS:
        return PYDANTIC_XML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_XML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_XML_TOKEN.sub(_pydantic_xml_replace, text)
