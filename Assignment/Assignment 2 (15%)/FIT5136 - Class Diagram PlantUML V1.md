# FIT5136 Class Diagram PlantUML

```plantuml
@startuml
left to right direction
skinparam classAttributeIconSize 0
hide methods

class Account {
  accountId: String
  firstName: String
  lastName: String
  email: String
  passwordHash: String
  /role: AccountRole
  accountStatus: AccountStatus
  createdAt: DateTime
}

class Student {
  studentId: String
  phoneNumber: String [0..1]
  /firstBookingCompleted: Boolean
}

class Admin {
  adminId: String
  isDefaultAdmin: Boolean
}

class Building {
  buildingId: String
  buildingName: String
  campus: String
  locationDescription: String [0..1]
}

class Room {
  roomId: String
  roomName: String
  capacity: Integer
  baseRateAUDPerHour: Decimal = 10.00
  standardEquipmentDescription: String[]
  roomCharacteristics: String [0..1]
}

class OpeningHours {
  openingHoursId: String
  openingWeek: DayOfWeek
  openingTime: Time
  closingTime: Time
}

class TimeSlot {
  date: Date
  startTime: Time
  endTime: Time
  /durationHours: Decimal
}

class Booking {
  bookingId: String
  bookingStatus: BookingStatus
  /roomFeeAUD: Decimal
  createdAt: DateTime
  checkInTime: DateTime [0..1]
  checkOutTime: DateTime [0..1]
  packageHoursApplied: Decimal
}

class EquipmentBundle {
  bundleId: String
  bundleName: String
  includedItemsDescription: String[]
  depositAmountAUD: Decimal
}

class EquipmentDeposit {
  depositId: String
  amountAUD: Decimal
  depositStatus: DepositStatus
  heldAt: DateTime
  refundedAt: DateTime [0..1]
  damageDeductedAUD: Decimal
  damageDescription: String [0..1]
}

class PackageEntitlement {
  entitlementId: String
  purchasedHours: Decimal
  hoursRemaining: Decimal
  priceAUD: Decimal
  purchasedAt: DateTime
  entitlementStatus: EntitlementStatus
}

class StudentWallet {
  walletId: String
  balanceAUD: Decimal
  currency: String
}

class MoneyTransaction {
  transactionId: String
  transactionType: TransactionType
  amountAUD: Decimal
  balanceAfter: Decimal
  occurredAt: DateTime
  referenceId: String [0..1]
  description: String [0..1]
}

class BookingBan {
  banId: String
  startDate: Date
  endDate: Date
  banStatus: BanStatus
  reason: String [0..1]
}

class StrikeRecord {
  strikeId: String
  strikeType: StrikeType
  occurredAt: DateTime
  reason: String [0..1]
}

class CancellationRecord {
  cancellationId: String
  cancelledAt: DateTime
  /isLateCancellation: Boolean
  reason: String [0..1]
}

class PromoCodeRedemption {
  redemptionId: String
  redeemedAt: DateTime
  appliedAmountAUD: Decimal [0..1]
  eligibilityChecked: Boolean
}

class PromoCode {
  promoCode: String
  eligibilityRule: String
  discountRuleDescription: String [0..1]
  active: Boolean
}

enum AccountRole {
  STUDENT
  ADMIN
}

enum AccountStatus {
  ACTIVE
  INACTIVE
}

enum BookingStatus {
  CONFIRMED
  CANCELLED
  CHECKED_IN
  CHECKED_OUT
  NO_SHOW
}

enum TransactionType {
  TOP_UP
  BOOKING_PAYMENT
  EQUIPMENT_DEPOSIT_HOLD
  EQUIPMENT_DEPOSIT_REFUND
  EQUIPMENT_DAMAGE_DEDUCTION
  PACKAGE_PURCHASE
}

enum DepositStatus {
  HELD
  REFUNDED
  PARTIALLY_DEDUCTED
  FULLY_DEDUCTED
}

enum StrikeType {
  LATE_CANCELLATION
  NO_SHOW
}

enum DayOfWeek {
  MONDAY
  TUESDAY
  WEDNESDAY
  THURSDAY
  FRIDAY
  SATURDAY
  SUNDAY
}

enum BanStatus {
  ACTIVE
  EXPIRED
}

enum RoomRecordStatus {
  ACTIVE
  RETIRED
}

enum AvailabilityStatus {
  AVAILABLE
  UNAVAILABLE
}

enum EntitlementStatus {
  ACTIVE
  EXHAUSTED
  EXPIRED
}

Student --|> Account
Admin --|> Account

Student "1" *-- "0..*" BookingBan : accumulates
Student "1" *-- "1" StudentWallet : own
Student "1" *-- "0..*" PackageEntitlement : own
Student "1" *-- "0..*" Booking : makes
Student "1" -- "0..*" PromoCodeRedemption : redeems

BookingBan "0..1" -- "0..*" StrikeRecord : triggered by
StrikeRecord "0..1" -- "1" CancellationRecord : may create

StudentWallet "1" *-- "0..*" MoneyTransaction : records
PackageEntitlement "0..1" -- "1" MoneyTransaction : purchased recorded by
PackageEntitlement "0..1" -- "0..*" Booking : referenced by

PromoCode "1" -- "0..*" PromoCodeRedemption : authorizes
Booking "1" *-- "0..1" PromoCodeRedemption : applies

TimeSlot "1" --* "1" Booking : has
Booking "1" *-- "0..1" CancellationRecord : cancellation
Booking "1" *-- "0..1" EquipmentDeposit : holds optional
Booking "0..1" -- "0..*" EquipmentBundle : requests
Booking "0..*" -- "1" Room : reserves

Admin "0..*" --o "0..*" Room : manage\nroom\nrecords
Admin "0..*" -- "0..*" Booking : updates check-in/check-out status

Building "1" o-- "0..*" Room : contains
Room "1" *-- "1..*" OpeningHours : defines schodule
@enduml
```
