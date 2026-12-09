from django.contrib import admin
from .models import (
    CustomUser, Category, SubCategory, CustomerRequirement,
    RequirementItem, Lead, LeadItem, LeadUpdate, LeadAssociateUpdate, DistrictFeedback, ManagerPermission,
    CommissionSetting, RegistrationCommission, Wallet, AssociateWalletLog, CommissionTransaction,
    WithdrawalRequest, RequirementAssignment, DistrictRequirementAssignment, LeadInstallment, Incentive, Notification,
    DailyFCReport
)

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'name', 'email', 'usertype', 'is_target_exempt', 'initial_withdrawal_percentage', 'is_active')
    list_filter = ('usertype', 'is_target_exempt', 'is_active')
    search_fields = ('username', 'name', 'email')
    
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal Info', {'fields': ('name', 'email', 'usertype', 'pass_word', 'initial_withdrawal_percentage')}),
        ('Assignments', {'fields': ('assigned_district', 'assigned_mandalam', 'created_by', 'accessible_districts', 'assigned_facilitation_centers', 'is_target_exempt')}),
        ('Bank Account Details', {'fields': ('bank_account_number', 'bank_ifsc', 'bank_account_holder', 'bank_phone')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'cat_type', 'created_at')
    list_filter = ('cat_type',)
    search_fields = ('name',)

@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_mandatory_target', 'mandatory_target_count')
    list_filter = ('category', 'is_mandatory_target')
    search_fields = ('name',)

class RequirementItemInline(admin.TabularInline):
    model = RequirementItem
    extra = 1

@admin.register(CustomerRequirement)
class CustomerRequirementAdmin(admin.ModelAdmin):
    list_display = ('title', 'customer', 'status', 'created_at')
    list_filter = ('status', 'category')
    search_fields = ('title', 'customer__name')
    inlines = [RequirementItemInline]

class LeadItemInline(admin.TabularInline):
    model = LeadItem
    extra = 1

class LeadUpdateInline(admin.TabularInline):
    model = LeadUpdate
    extra = 0

@admin.register(Lead)
class LeadAdmin(admin.ModelAdmin):
    list_display = ('name', 'requirement', 'status', 'current_level', 'payment_mode', 'requested_installment', 'invoice_sent', 'created_at')
    list_filter = ('status', 'current_level', 'payment_mode', 'requested_installment', 'is_manager_pinged', 'has_district_feedback', 'invoice_sent')
    search_fields = ('name', 'phone', 'requirement__title')
    inlines = [LeadItemInline, LeadUpdateInline]

@admin.register(CommissionSetting)
class CommissionSettingAdmin(admin.ModelAdmin):
    list_display = ('usertype', 'percentage', 'updated_at')

@admin.register(RegistrationCommission)
class RegistrationCommissionAdmin(admin.ModelAdmin):
    list_display = ('usertype', 'total_amount', 'superadmin_amount', 'district_amount', 'mandalam_amount')

@admin.register(Wallet)
class WalletAdmin(admin.ModelAdmin):
    list_display = ('user', 'balance', 'pending_balance', 'total_earned', 'total_withdrawal_earned', 'withdrawn_amount')
    search_fields = ('user__name', 'user__username')

@admin.register(AssociateWalletLog)
class AssociateWalletLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'lead', 'log_type', 'amount', 'created_at')
    list_filter = ('log_type', 'created_at')
    search_fields = ('user__name', 'user__username', 'description')

@admin.register(CommissionTransaction)
class CommissionTransactionAdmin(admin.ModelAdmin):
    list_display = ('user', 'amount', 'transaction_type', 'created_at')
    list_filter = ('transaction_type',)
    search_fields = ('user__name', 'description')

@admin.register(WithdrawalRequest)
class WithdrawalRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'request_type', 'amount', 'status', 'account_number', 'created_at')
    list_filter = ('request_type', 'status')
    search_fields = ('user__name', 'account_number', 'account_holder')
    readonly_fields = ('created_at', 'updated_at')
    
    fieldsets = (
        ('Request Info', {'fields': ('user', 'request_type', 'amount', 'status', 'remarks')}),
        ('Bank Details (Used for this payout)', {
            'fields': ('account_number', 'ifsc_code', 'account_holder', 'phone_linked'),
            'description': 'These were the details provided by the user at the time of request.'
        }),
        ('Metadata', {'fields': ('created_at', 'updated_at')}),
    )

@admin.register(DistrictRequirementAssignment)
class DistrictRequirementAssignmentAdmin(admin.ModelAdmin):
    list_display = ('requirement_item', 'district', 'assigned_count', 'assigned_by', 'created_at')
    list_filter = ('district', 'assigned_by')
    search_fields = ('requirement_item__requirement__title', 'district__name')

@admin.register(RequirementAssignment)
class RequirementAssignmentAdmin(admin.ModelAdmin):
    list_display = ('requirement_item', 'facilitation_center', 'assigned_count', 'assigned_by', 'created_at')
    list_filter = ('facilitation_center', 'assigned_by')
    search_fields = ('requirement_item__requirement__title', 'facilitation_center__name')

@admin.register(LeadInstallment)
class LeadInstallmentAdmin(admin.ModelAdmin):
    list_display = ('lead', 'installment_number', 'amount', 'due_date', 'status', 'invoice_sent', 'razorpay_payment_id', 'created_at')
    list_filter = ('status', 'invoice_sent')
    search_fields = ('lead__name', 'razorpay_payment_id')

@admin.register(LeadAssociateUpdate)
class LeadAssociateUpdateAdmin(admin.ModelAdmin):
    list_display = ('lead', 'user', 'created_at')
    search_fields = ('lead__name', 'user__name', 'update_text')
    list_filter = ('user__usertype',)

@admin.register(Incentive)
class IncentiveAdmin(admin.ModelAdmin):
    list_display = ('incentive_type', 'lead_from', 'lead_to', 'district_franchise_incentive', 'feciliattion_center_incentive', 'digital_franchise_incentive', 'is_active', 'created_by', 'created_at')
    list_filter = ('incentive_type', 'is_active', 'created_by')
    search_fields = ('incentive_type',)

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('recipient', 'actor', 'verb', 'is_read', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('recipient__name', 'verb')

@admin.register(DistrictFeedback)
class DistrictFeedbackAdmin(admin.ModelAdmin):
    list_display = ('lead', 'district_user', 'created_at')
    search_fields = ('lead__name', 'district_user__name', 'district_user__username', 'feedback_text')
    list_filter = ('created_at',)

@admin.register(ManagerPermission)
class ManagerPermissionAdmin(admin.ModelAdmin):
    list_display = ('user', 'can_access_requirements', 'df_can_view', 'fc_can_view', 'leads_access', 'confirmed_leads_access')
    search_fields = ('user__name', 'user__username')

@admin.register(DailyFCReport)
class DailyFCReportAdmin(admin.ModelAdmin):
    list_display = ('fc', 'district', 'report_date', 'connected_leads', 'warm_leads', 'followup_leads', 'not_interested_leads', 'created_by', 'updated_at')
    list_filter = ('report_date', 'district')
    search_fields = ('fc__name', 'fc__email', 'district__name', 'remarks', 'special_note')
    date_hierarchy = 'report_date'
