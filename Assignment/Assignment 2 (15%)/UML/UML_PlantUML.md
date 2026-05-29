# UML PlantUML

## Feature 1A – Registration and Authentication

```plantuml
@startuml
left to right direction

actor "Student" as Student
actor "Administer" as Administer

rectangle "MSSRB - Registration, Login, and Account Management" {
  usecase "Register\nStudent\nAccount" as UC_RegisterStudentAccount
  usecase "Register\nAdminister\nAccount" as UC_RegisterAdministerAccount
  usecase "Validate\nRegistration\nDetails" as UC_ValidateRegistrationDetails
  usecase "Login" as UC_Login
  usecase "Log out" as UC_LogOut
}

Student -- UC_RegisterStudentAccount
Student -- UC_Login
Student -- UC_LogOut

Administer -- UC_RegisterAdministerAccount
Administer -- UC_Login
Administer -- UC_LogOut

UC_RegisterStudentAccount ..> UC_ValidateRegistrationDetails : <<include>>
UC_RegisterAdministerAccount ..> UC_ValidateRegistrationDetails : <<include>>
@enduml
```

## Feature 1B – Student Funds and Entitlements

```plantuml
@startuml
left to right direction

actor "Student" as Student

rectangle "MSSRB - Student Funds and Entitlements" {
  usecase "Purchase\nPackage Deal" as UC_PurchasePackageDeal
  usecase "View balance" as UC_ViewBalance
  usecase "Add Funds" as UC_AddFunds
  usecase "View Money\nHistory" as UC_ViewMoneyHistory
  usecase "View\nEntitlement\nBalance" as UC_ViewEntitlementBalance
  usecase "Record\nMoney\nTransaction" as UC_RecordMoneyTransaction
}

Student -- UC_PurchasePackageDeal
Student -- UC_ViewBalance
Student -- UC_AddFunds
Student -- UC_ViewMoneyHistory
Student -- UC_ViewEntitlementBalance

UC_PurchasePackageDeal ..> UC_RecordMoneyTransaction : <<include>>
UC_AddFunds ..> UC_RecordMoneyTransaction : <<include>>
@enduml
```

## Feature 1C – Profile and History

```plantuml
@startuml
left to right direction

actor "Student" as Student

rectangle "MSSRB - Student Profile and Activity History" {
  usecase "View Activity\nHistory" as UC_ViewActivityHistory
  usecase "View Profile" as UC_ViewProfile
  usecase "Edit Phone\nNumber" as UC_EditPhoneNumber
}

Student -- UC_ViewActivityHistory
Student -- UC_ViewProfile

UC_EditPhoneNumber ..> UC_ViewProfile : <<extend>>
@enduml
```

## Feature 2A – Admin Room Management

```plantuml
@startuml
left to right direction

actor "Administrator" as Administrator

rectangle "MSSRB-Admin Room Management" {
  usecase "View Room\nRecord" as UC_ViewRoomRecord
  usecase "View Room\nRecord\nDetails" as UC_ViewRoomRecordDetails
  usecase "Create Room" as UC_CreateRoom
  usecase "Update Room" as UC_UpdateRoom
  usecase "Delete Room" as UC_DeleteRoom
  usecase "Update Room\nOperational\nStatus" as UC_UpdateRoomOperationalStatus
  usecase "Manage\nRoom Pricing\n/Equipment" as UC_ManageRoomPricingEquipment
  usecase "Validate\nRoom Date" as UC_ValidateRoomDate
  usecase "Block Room\nDeletion" as UC_BlockRoomDeletion
}

Administrator -- UC_ViewRoomRecord
Administrator -- UC_ViewRoomRecordDetails
Administrator -- UC_CreateRoom
Administrator -- UC_UpdateRoom
Administrator -- UC_DeleteRoom
Administrator -- UC_UpdateRoomOperationalStatus
Administrator -- UC_ManageRoomPricingEquipment

UC_CreateRoom ..> UC_ValidateRoomDate : <<include>>
UC_UpdateRoom ..> UC_ValidateRoomDate : <<include>>
UC_BlockRoomDeletion ..> UC_DeleteRoom : <<extend>>
@enduml
```

## Feature 2B – Admin Booking Status and Equipment Return

```plantuml
@startuml
left to right direction

actor "Administrator" as Administrator

rectangle "MSSRB-Admin Booking Status and Equipment Return" {
  usecase "View Booking\nRecords" as UC_ViewBookingRecords
  usecase "Update\nCheck-in\nStatus" as UC_UpdateCheckInStatus
  usecase "Update\nCheck-out\nStatus" as UC_UpdateCheckOutStatus
  usecase "Process\nEquipment\nReturn" as UC_ProcessEquipmentReturn
  usecase "Refund\nEquipment\nDeposit" as UC_RefundEquipmentDeposit
  usecase "Record\nDamage\nDeduction" as UC_RecordDamageDeduction
  usecase "Record Money\nTransaction" as UC_RecordMoneyTransaction
}

Administrator -- UC_ViewBookingRecords
Administrator -- UC_UpdateCheckInStatus
Administrator -- UC_UpdateCheckOutStatus

UC_ProcessEquipmentReturn ..> UC_UpdateCheckOutStatus : <<extend>>
UC_RefundEquipmentDeposit ..> UC_ProcessEquipmentReturn : <<extend>>
UC_RecordDamageDeduction ..> UC_ProcessEquipmentReturn : <<extend>>
UC_RefundEquipmentDeposit ..> UC_RecordMoneyTransaction : <<include>>
UC_RecordDamageDeduction ..> UC_RecordMoneyTransaction : <<include>>
@enduml
```

## Feature 3 – Student Room Discovery

```plantuml
@startuml
left to right direction

actor "Student" as Student

rectangle "MSSRB- Student Room Discovery" {
  usecase "Filter Rooms" as UC_FilterRooms
  usecase "Browse\nRooms" as UC_BrowseRooms
  usecase "View Room\nDetails" as UC_ViewRoomDetails
  usecase "Check Slot\nAvailability" as UC_CheckSlotAvailability
}

Student -- UC_FilterRooms
Student -- UC_BrowseRooms
Student -- UC_ViewRoomDetails

UC_FilterRooms ..> UC_CheckSlotAvailability : <<include>>
UC_BrowseRooms ..> UC_CheckSlotAvailability : <<include>>
@enduml
```

## Feature 4A - Student Booking and Checkout

```plantuml
@startuml
left to right direction

actor "Student" as Student

rectangle "MSSRB- Student Booking and Checkout" {
  usecase "Cancel\nCheckout" as UC_CancelCheckout
  usecase "Use Package\nHours" as UC_UsePackageHours
  usecase "Modify\nBooking\nDetails" as UC_ModifyBookingDetails
  usecase "Apply Promo\ncode" as UC_ApplyPromoCode
  usecase "Review\nBooking\nSummary" as UC_ReviewBookingSummary
  usecase "Create\nBooking\nRequest" as UC_CreateBookingRequest
  usecase "Request\nEquipment\nBundle" as UC_RequestEquipmentBundle
  usecase "Confirm\nBooking" as UC_ConfirmBooking
  usecase "Verify Funds\nor\nEntitlements" as UC_VerifyFundsOrEntitlements
  usecase "Check Slot\nAvailability" as UC_CheckSlotAvailability
  usecase "Verify\nBooking\nEligibility" as UC_VerifyBookingEligibility
  usecase "Record\nMoney\nTransaction" as UC_RecordMoneyTransaction
}

Student -- UC_ReviewBookingSummary
Student -- UC_CreateBookingRequest
Student -- UC_ConfirmBooking

UC_CancelCheckout ..> UC_ReviewBookingSummary : <<extend>>
UC_UsePackageHours ..> UC_ReviewBookingSummary : <<extend>>
UC_ModifyBookingDetails ..> UC_ReviewBookingSummary : <<extend>>
UC_ApplyPromoCode ..> UC_ReviewBookingSummary : <<extend>>
UC_RequestEquipmentBundle ..> UC_CreateBookingRequest : <<extend>>

UC_ReviewBookingSummary ..> UC_VerifyFundsOrEntitlements : <<include>>
UC_CreateBookingRequest ..> UC_CheckSlotAvailability : <<include>>
UC_CreateBookingRequest ..> UC_VerifyBookingEligibility : <<include>>
UC_ConfirmBooking ..> UC_VerifyFundsOrEntitlements : <<include>>
UC_ConfirmBooking ..> UC_CheckSlotAvailability : <<include>>
UC_ConfirmBooking ..> UC_VerifyBookingEligibility : <<include>>
UC_ConfirmBooking ..> UC_RecordMoneyTransaction : <<include>>
@enduml
```

## Feature 4B - Student Booking Management and Cancellation

```plantuml
@startuml
left to right direction

actor "Student" as Student

rectangle "MSSRB- Student Booking Management and Cancellation" {
  usecase "View My\nBookings" as UC_ViewMyBookings
  usecase "View Booking\nDetails" as UC_ViewBookingDetails
  usecase "Activate\nBooking Ban" as UC_ActivateBookingBan
  usecase "Cancel\nBooking" as UC_CancelBooking
  usecase "Record Late\nCancellation\nStrike" as UC_RecordLateCancellationStrike
}

Student -- UC_ViewMyBookings
Student -- UC_ViewBookingDetails
Student -- UC_ActivateBookingBan
Student -- UC_CancelBooking

UC_ActivateBookingBan ..> UC_RecordLateCancellationStrike : <<extend>>
UC_RecordLateCancellationStrike ..> UC_CancelBooking : <<extend>>
@enduml
```
