import QtQuick
import QtQuick.Layouts

Item {
    id: root

    property string label: "METER"
    property real value: 0.5
    property color trackColor: "#2a1b12"
    property color fillColor: "#d58a3a"
    property color borderColor: "#6f4931"
    property color textColor: "#ead8b7"
    property int meterHeight: 10

    implicitWidth: 220
    implicitHeight: layout.implicitHeight

    ColumnLayout {
        id: layout
        anchors.fill: parent
        spacing: 6

        RowLayout {
            Layout.fillWidth: true

            Text {
                text: root.label
                color: root.textColor
                font.pixelSize: 11
                font.bold: true
            }

            Text {
                Layout.alignment: Qt.AlignRight
                text: `${Math.round(Math.max(0, Math.min(1, root.value)) * 100)}%`
                color: root.textColor
                opacity: 0.78
                font.pixelSize: 11
            }
        }

        Rectangle {
            id: track
            Layout.fillWidth: true
            implicitHeight: root.meterHeight
            radius: root.meterHeight / 2
            color: root.trackColor
            border.color: root.borderColor
            border.width: 1

            Rectangle {
                anchors.left: parent.left
                anchors.top: parent.top
                anchors.bottom: parent.bottom
                width: Math.max(parent.height, parent.width * Math.max(0, Math.min(1, root.value)))
                radius: parent.radius
                color: root.fillColor
                opacity: 0.9
            }
        }
    }
}
